"""Register targets without consulting the six benchmark estimates."""
import json,re,sys
from pathlib import Path
from decimal import Decimal
from collections import Counter
root=Path('..')
read=lambda p:json.loads(Path(p).read_text())
index={r['paper_id']:r for r in read(root/'analyses/treatment-cardinality/index.json')}
verified={
    'aeraej-13':dict(published='-0.044',source="Table 4, col. 1 (Tobin’s Q). Table transcription in the source audit, lines 72–75; model at lines 115–120."),
    'aeraej-57':dict(published='0.0170',source="Table 3, p. 271, At work, Simple (82,907 observations). https://www.kellogg.northwestern.edu/faculty/garthwaite/htm/Evans_Garthwaite_EITC.pdf"),
    'aeraej-63':dict(published='0.0917',source="Online Appendix Table 3, panel A.i, col. 1 (no controls). https://assets.aeaweb.org/asset-server/files/6526.pdf"),
    'aeraej-420':dict(published='0.232',source="December 2014 author manuscript, Table 1, col. 1, EC10 × Post 86. https://www.econ.umd.edu/sites/www.econ.umd.edu/files/pubs/tpu_final.pdf")
}
for folder in ['hull','publicstudies','classics']:
    f=Path(folder)/'verified.json'
    if f.exists():verified.update(read(f))
special={
 13:('Table 4, col. 1','q ~ pctundw13post20 + pctundw13trend + lLassets + surplus3 | RRid + year',1084),
 57:('Table 3, Simple, At work','at_work ~ twoplus_kids + eitc_expand + dd_treatment',82907),
 63:('Appendix Table 3, A.i, col. 1','guilty_jury_dummy ~ not_death_punishable | year + month + offencesubcat_cat',104910),
 159:('Table 5, Panel A, col. 1','l_subsidy_rate ~ cgvo | v_id + year',2102),
 420:('Table 1, col. 1','ln_total_all ~ eu_10_post + eu_es_post + ln_rgdp + ln_def + ln_ex | country + year',1305)
}
notes={
 13:'The saved data also support a binary event study. Here the target is continuous pre-period underwriting exposure interacted with the post period.',
 14:'The archive gives a numerical figure contrast rather than a printed table cell.',
 38:'The post indicator equals the sum of the 2013–17 year dummies. The interaction remains in the regression; the redundant main effect is omitted.',
 56:'The 63 exhaustive patent-year indicators sum to one. Absorbing grant year jointly with class removes the redundant direction while preserving the treatment slope.',
 57:'The deposited at_work indicator records employment or self-employment. Its pre-expansion treatment mean is 0.580. Labor-force participation would also count job seekers.',
 112:'The target is vit, the trend interaction, rather than the level coefficient vi.',
 125:'Total population and density each enter interacted with all years. Their sums are unit constants, so the 2013 interaction of each is absorbed into the individual effects.',
 159:'Table sample before any treatment-reversal filters. The author Stata benchmark is 0.1941734614.',
 161:'A circulating 2016 draft has a different estimate (11.630) and standard error. This comparison uses the archived specification and numeric target.',
 164:'Event-time coefficient four steps beyond the omitted IPOyear = 11 category, from the archive figure specification.',
 174:'Uses the archive’s preadjusted pitch-level columns. Upstream player and umpire adjustment is outside the timer.',
 420:'Country and calendar-year dummies are represented by two sets of absorbed indicators.',
 455:'Age in days is a linear combination of commissioning and observation dates. Its linear term is absorbed by reactor and date effects. Age squared and cubed remain.'
}
def aea(i):
    pid=f'aeraej-{i}'; z=read(f'private/{pid}.json');r=index[pid]
    if i in special: spec,formula,nt=special[i]
    else:
        m=read(next(root.glob(f'analyses/new-library/tranche*/{pid}/source-metadata.json')))
        formula=' '.join(m['formula'].split())
        if formula.startswith('list(linear = '):
            formula=formula[len('list(linear = '):-1].replace(', fixef = ~',' | ')
        nt=int(r['headline_n']) if r['headline_n'].isdigit() else None
        spec=(r['headline_table']+' · '+r['headline_result_id']).strip(' ·')
    if i==56:formula="count_usa ~ treat + count_for_2 | class_id + grant_year"
    ref=r['headline_beta']
    kind='indexed' if abs(Decimal(ref).as_tuple().exponent)<=5 and i not in (14,164) else 'numeric'
    source='DiD Replication Library, '+pid+', '+spec+'; archived headline value.'
    if pid in verified:
        ref=verified[pid]['published'];source=verified[pid]['source'];kind='printed'
    if i==164:
        spec='Table 2 · IPOyear 15'
        if pid not in verified:source='DiD Replication Library, aeraej-164, fig1_es.'
    if i==544:spec="Table 4, col. 1 (2016 manuscript)"
    if i==456:nt=91110
    if i==114:nt=1487
    if i==14:
        spec='Figure A7 · DiD'
        source='Figure A7, Greece. The web appendix (p. 45) describes a 10 percentage point estimate; the annotation is an elasticity. The benchmark uses the archived raw contrast. https://www.aeaweb.org/aer/data/aug2013/20110734_app.pdf'
    note=notes.get(i,'')
    if nt and z['n']!=nt and i!=114:
        note+=f" The indexed sample is {nt:,} versus {z['n']:,} fitted rows. This is a coefficient comparison only."
    z.update(title=r['title'],authors=r['authors'],doi=r['doi'],year=int(r['year']),
             formula=formula,spec=spec,target=str(ref),kind=kind,source=source,notes=note.strip(),
             source_n=z['n'],target_n=nt,group='AER / AEJ')
    return z
def adapt(r,group):
    z=r.copy()
    z['target']=z.pop('published')
    z['kind']='numeric' if z['id']=='hull-16' else 'printed'
    if z['id'] in verified:
        z.update(target=verified[z['id']]['published'],source=verified[z['id']]['source'],kind='printed')
    if z['id']=='hull-03':z['target_n']=166736
    if z['id']=='hull-09':z['target_n']=12992
    if z['id']=='hull-07':z['notes']='The country code NA denotes Namibia. Reading the original file literally preserves all 20 of these observations in the country-by-year effects.'
    if z['id']=='hull-16':z['source']+=' https://raw.githubusercontent.com/hollina/duke-replication/main/analysis/output/sr_output_vary_spec.txt'
    z['group']=group
    z.setdefault('source_n',z['n'])
    return z

def build():
    a=[aea(i) for i in sorted(int(p.stem.split('-')[1]) for p in Path('private').glob('aeraej-*.json')) if i not in (28,42,48,113,171)]
    a+=[adapt(r,'Hull') for r in read('hull/manifest.json') if r['published'] is not None]
    for d in ('publicstudies','classics'):
        p=Path(d)/'manifest.json'
        if p.exists():
            a+=[adapt(r,'Public supplement') for r in read(p) if r.get('published') is not None]
    if Path('selection.txt').exists():
        selection=Path('selection.txt').read_text().split()
        byid={r['id']:r for r in a}
        a=[byid[k] for k in selection]
    assert len({r['id'] for r in a})==len(a)
    for r in a:
        csv=Path(f"private/inputs/{r['id']}.csv")
        with csv.open() as f: header=f.readline().strip().split(',')
        r['slopes']=sum(x.startswith('x') for x in header)
        r['fe']=sum(x.startswith('f') for x in header)
        r['doi']=re.sub('^https?://(dx[.])?doi.org/','',str(r.get('doi') or ''))
        r['target']=str(r['target']).replace('−','-')
        assert Decimal(r['target']).is_finite()
        if r['kind']=='numeric':
            r['tol']=1e-6*max(1,abs(float(r['target'])))
        else:
            r['tol']=float(Decimal('0.5')*Decimal(10)**Decimal(r['target']).as_tuple().exponent)
    print(len(a),Counter(r['kind'] for r in a),Counter(r['group'] for r in a))
    print("Duplicates:",[k for k,v in Counter(r['doi'].lower() for r in a if r['doi']).items() if v>1])
    Path('results/papers.json').write_text(json.dumps(a,indent=2,ensure_ascii=False)+'\n')
if __name__=='__main__':build()
