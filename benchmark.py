"""Matched-sample, single-process-at-a-time benchmark. Call from project root."""
import os
for var in ("RAYON_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "OMP_NUM_THREADS",
            "OPENBLAS_NUM_THREADS", "BLIS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[var] = "1"
import argparse, gc, hashlib, json, random, subprocess, sys, time
from pathlib import Path
import numpy as np
import pandas as pd
import scipy.linalg as la
from statsmodels.regression.linear_model import WLS
import crabbymetrics as cm
import pyfixest as pf
from pyfixest.demeaners import MapDemeaner
from pyensmallen import L_BFGS
from threadpoolctl import threadpool_limits

ENGINES = ['statsmodels','pyfixest','crabbymetrics','rust','pyensmallen','cpp']
NATIVE = {'rust':'rust/target/release/bench-rust','cpp':'cpp/bench-cpp'}
ROOT = Path('private/inputs')
OUT = Path('private/runs')
OUT.mkdir(exist_ok=True,parents=True)

def absorb(z, groups, w):
    """In-place cyclic projections. Columns are unit RMS on entry."""
    factors = [(g, np.bincount(g, weights=w)) for g in groups]
    if not factors:
        return
    for sweep in range(10000):
        largest = 0.
        for g, weight in factors:
            for col in z.T:
                means = np.bincount(g, weights=w*col)/weight
                largest = max(largest, np.abs(means).max())
                col -= means[g]
        if len(factors)==1 or largest <= 1e-12:
            return
    raise ArithmeticError("Projection failed to converge")

def fit(engine, frame):
    fs = [c for c in frame if c.startswith('f')]
    xs = [c for c in frame if c.startswith('x')]
    w = frame['w'].to_numpy(dtype=float)
    w = w/w.mean()
    z = np.array(frame[['y']+xs], dtype=float, order='F', copy=True)
    scale = np.sqrt(np.einsum('ij,i,ij->j', z, w, z)/len(z))
    if (scale<=0).any(): raise ValueError("Zero column")
    z /= scale
    factor = scale[0]/scale[1]
    if engine == 'pyfixest':
        d = pd.DataFrame(z,columns=['y']+xs)
        for f in fs: d[f] = frame[f]
        d['w'] = w
        fml = 'y ~ 0 + ' + ' + '.join(xs)
        if fs: fml += ' | ' + ' + '.join(fs)
        model = pf.feols(fml, data=d, weights='w', vcov='iid', fixef_rm='none',
                         collin_tol=1e-12, copy_data=False, store_data=False,
                         demeaner=MapDemeaner(backend='rust',fixef_tol=1e-12))
        if model._N!=len(d) or len(model.coef())!=len(xs):
            raise ValueError('Design changed during feols estimation')
        return factor*model.coef()['x0']
    if engine == 'crabbymetrics':
        X,y=z[:,1:],z[:,0]
        if fs:
            model=cm.FixedEffectsOLS(1e-12,10000)
            model.fit_weighted(X,frame[fs].to_numpy(dtype=np.uint32),y,w)
        else:
            # OLS adds its own intercept. A symmetric ± pair of copies
            # enforces a zero intercept for genuine through-origin designs.
            ones=np.flatnonzero((X==1.).all(axis=0))
            if len(ones) and ones[0]!=0:
                X=np.delete(X,ones[0],axis=1)
            else:
                X=np.vstack((X,-X)); y=np.r_[y,-y]; w=np.tile(w,2)
            model=cm.OLS()
            model.fit_weighted(X,y,w)
        summary=model.summary('vanilla')
        if not summary.get('converged',True): raise ArithmeticError("Absorption did not converge")
        return factor*summary['coef'][0]
    absorb(z,[frame[f].to_numpy(dtype=np.int64) for f in fs],w)
    X,y=z[:,1:],z[:,0]
    if engine == 'statsmodels':
        return factor*WLS(y,X,weights=w,hasconst=False).fit().params[0]
    if engine == 'pyensmallen':
        # Work in orthonormal coordinates; the objective is evaluated on
        # observations. No regression coefficients initialize the optimizer.
        z *= np.sqrt(w)[:,None]
        Q,R=la.qr(X,mode='economic',check_finite=False)
        def loss(theta,grad):
            resid=Q@theta-y
            grad[:]=Q.T@resid
            return 0.5*(resid@resid)
        optimizer=L_BFGS(10,200,1e-4,0.9,1e-12,1e-15,50)
        theta=optimizer.optimize(loss,np.zeros(X.shape[1]))
        if np.linalg.norm(Q.T@(Q@theta-y))>1e-10*np.sqrt(len(y)):
            raise ArithmeticError('LBFGS stationarity check failed')
        return factor*la.solve_triangular(R,theta,check_finite=False)[0]
    raise KeyError(engine)

def run(engine,path,reps):
    if engine in NATIVE:
        p=subprocess.run([NATIVE[engine],str(path),str(reps)],capture_output=True,text=True,timeout=480)
        if p.returncode: raise RuntimeError(p.stderr[-300:] or f'exit {p.returncode}')
        out=json.loads(p.stdout)
    else:
        t=time.perf_counter_ns()
        d=pd.read_csv(path, float_precision='round_trip')
        read=(time.perf_counter_ns()-t)/1e6
        warm=fit(engine,d)
        times=[]
        for _ in range(reps):
            t=time.perf_counter_ns()
            b=fit(engine,d)
            times.append((time.perf_counter_ns()-t)/1e6)
            if not np.isclose(warm,b,rtol=1e-10,atol=1e-11):
                raise ArithmeticError("Nonrepeatable fit")
        out=dict(beta=float(b),fit_ms=times,read_ms=read)
    assert len(out['fit_ms'])==reps and min(out['fit_ms'])>0 and np.isfinite(out['beta'])
    return out

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('ids',nargs='*')
    ap.add_argument('--reps',type=int,default=3)
    ap.add_argument('--force',action='store_true')
    ap.add_argument('--engines',default=','.join(ENGINES))
    ap.add_argument('--pilot',action='store_true')
    args=ap.parse_args()
    ids=args.ids or [a['id'] for a in json.load(open('results/papers.json'))]
    for pid in ids:
        path=ROOT/(pid+'.csv')
        with open(path,'rb') as f:
            stamp=hashlib.file_digest(f,'sha256').hexdigest()
        engines=args.engines.split(',')
        random.Random('llvb-01-'+pid).shuffle(engines)
        for e in engines:
            name=OUT/f'{pid}_{e}.json'
            if not args.pilot and name.exists() and not args.force:
                old=json.loads(name.read_text())
                if old.get('sha256')==stamp and len(old.get('fit_ms',[]))==args.reps: continue
            gc.collect()
            row=dict(id=pid,engine=e,sha256=stamp)
            try:
                row.update(run(e,path,args.reps))
                print(pid,e,'%.10g'%row['beta'],'%.3f ms'%np.median(row['fit_ms']),flush=True)
            except (Exception,BaseException) as ex:
                if isinstance(ex,(SystemExit,KeyboardInterrupt)): raise
                row.update(error=(type(ex).__name__+': '+str(ex))[:400])
                print(pid,e,'ERROR',row['error'],flush=True)
            if not args.pilot: name.write_text(json.dumps(row,allow_nan=False))
if __name__=='__main__':
    with threadpool_limits(1): main()
