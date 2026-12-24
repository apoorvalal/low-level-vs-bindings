"""Run with the parent archive Python (with pyarrow)."""
import pandas as pd, json
d=pd.read_parquet('../analyses/new-library/he-wang/panel.parquet').dropna()
assert len(d)==2102
z=pd.DataFrame(dict(y=d.l_subsidy_rate.astype(float),w=1,f0=pd.factorize(d.v_id)[0],
                    f1=pd.factorize(d.year)[0],x0=d.cgvo))
z.to_csv('private/inputs/aeraej-159.csv',index=False)
json.dump(dict(id="aeraej-159",n=len(z),term="cgvo",reference=0.19417346141066982,
               columns=["cgvo"],effects=["v_id","year"],weighted=False),
          open("private/aeraej-159.json","w"))
