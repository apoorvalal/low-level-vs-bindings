"""Validate all paper/engine inputs and collect only aggregate run records."""
import csv, json, hashlib, math
from statistics import median
from pathlib import Path
from collections import Counter
engines='statsmodels pyfixest crabbymetrics rust pyensmallen cpp'.split()

def collect():
    papers=json.loads(Path('results/papers.json').read_text())
    assert len({r['id'] for r in papers})==len(papers)
    assert len({r['title'].lower().strip() for r in papers})==len(papers)
    assert len(set(p['doi'].lower() for p in papers if p['doi']))==sum(bool(p['doi']) for p in papers)
    rows=[]
    for p in papers:
        pid=p['id']
        source=Path('private/inputs',pid+'.csv')
        with source.open('rb') as fd:
            h=hashlib.sha256()
            n=-1
            while block:=fd.read(2**20):
                h.update(block)
                n+=block.count(b'\n')
            assert n==p['n'],(pid,n,p['n'])
        ref=p.get('reference')
        for e in engines:
            result=Path('private/runs',f'{pid}_{e}.json')
            r=json.loads(result.read_text())
            assert (r['id'],r['engine'],r['sha256'])==(pid,e,h.hexdigest()),pid
            b=r.get('beta')
            t=r.get('fit_ms',[])
            row={k:p[k] for k in ('id','title','authors','year','doi','group','spec','term','n','source_n','fe','slopes','kind','target','tol')}
            row.update(engine=e,source_ref=ref,estimate=b,abs_error=None,source_error=None,match=False,fit_ms=None,read_ms=r.get('read_ms'),rep1_ms=None,rep2_ms=None,rep3_ms=None,error=r.get('error',''),input_sha256=r['sha256'])
            if b is not None:
                assert len(t)==3 and all(v>0 and math.isfinite(v) for v in t) and math.isfinite(b)
                gap=abs(b-float(p['target']))
                row.update(fit_ms=median(t),rep1_ms=t[0],rep2_ms=t[1],rep3_ms=t[2],
                           abs_error=gap,source_error=abs(b-ref) if ref is not None else None,match=gap<=p['tol']+1e-14)
            rows.append(row)
    assert len(papers)==100
    print(Counter(p['kind'] for p in papers),len(rows),'estimates',sum(r['match'] for r in rows),'pass')
    for r in rows:
        if not r['match']:print(r['id'],r['engine'],r['estimate'],r['target'],r['error'])
    with open('results/estimates.csv','w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys())
        w.writeheader(); w.writerows(rows)
    Path('results/runs.json').write_text(json.dumps([{k:v for k,v in r.items() if k in (
        'id','engine','estimate','abs_error','source_error','match','fit_ms','read_ms','rep1_ms','rep2_ms','rep3_ms','error')} for r in rows],ensure_ascii=False,indent=1))
if __name__=='__main__': collect()
