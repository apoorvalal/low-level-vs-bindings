"""Rebuild the public-source design tables; private CSVs are never published.

Run with uv run python publicstudies/prepare.py from the benchmark root.
The input builder does no estimation. Published targets are transcribed from
the indicated sources independently of this script's model matrices.
"""
from io import BytesIO
from pathlib import Path
import hashlib
import json
import subprocess
import zipfile

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
INPUTS = HERE.parent / "private" / "inputs"
INPUTS.mkdir(parents=True, exist_ok=True)
RDATA = "https://vincentarelbundock.github.io/Rdatasets/csv/"
MIX = "https://raw.githubusercontent.com/scunning1975/mixtape/master/"
JASA = "https://users.nber.org/~rdehejia/papers/dehejia_wahba_jasa.pdf"
records = []
hashes = {}
locks = HERE / "downloads.json"
pinned = json.loads(locks.read_text()) if locks.is_file() else {}


def fetch(url):
    # All downloads are public datasets. Validate their hashes before parsing.
    data = subprocess.check_output(["curl", "-fsSL", "--retry", "2", "--max-time", "90", url])
    hashes[url] = hashlib.sha256(data).hexdigest()
    if url in pinned and hashes[url] != pinned[url]:
        raise ValueError(f"public data changed: {url}")
    return BytesIO(data)


def rd(name):
    return pd.read_csv(fetch(RDATA + name + ".csv"))


def emit(slug, title, doi, authors, year, term, spec, formula, n, published, source, notes,
         y, x, fe=(), weight=1, reference=None):
    paper = "pub-" + slug
    frame = pd.DataFrame({"y": np.asarray(y, dtype=float), "w": np.asarray(weight, dtype=float)})
    for i, group in enumerate(fe):
        frame[f"f{i}"] = pd.factorize(group, sort=True)[0]
        assert frame[f"f{i}"].min() == 0
    for i, v in enumerate(x):
        frame[f"x{i}"] = np.asarray(v, dtype=float)
    if not fe:
        frame[f"x{len(x)}"] = 1
    assert len(frame) == n and np.isfinite(frame.to_numpy()).all() and (frame.w > 0).all()
    frame.to_csv(INPUTS / f"{paper}.csv", index=False, float_format="%.17g")
    records.append(dict(id=paper, title=title, doi=doi, authors=authors, year=year, term=term,
                        spec=spec, formula=formula, n=n, reference=reference,
                        published=published, source=source, notes=notes))


# Card's check.sas uses missing starts as exclusions except for permanent closures.
with zipfile.ZipFile(fetch("https://davidcard.berkeley.edu/data_sets/njmin.zip")) as z:
    d = pd.read_csv(z.open("public.dat"), sep=r"\s+", header=None, na_values=".")
change = d[31] + 0.5*d[32] + d[33] - d[11] - 0.5*d[12] - d[13]
use = change.notna() & ((d[28] == 3) | (d[14].notna() & d[34].notna()))
emit("ck94", "Minimum Wages and Employment: A Case Study of the Fast-Food Industry in New Jersey and Pennsylvania",
     "", "David Card; Alan B. Krueger", 1994, "New Jersey", "Table 4, model (i), row 1",
     "Δ FTE employment ~ New Jersey", 357, "2.33",
     "AER 84, p. 780, Table 4(i). https://davidcard.berkeley.edu/papers/njmin-aer.pdf",
     "Card’s njmin.zip, public.dat and check.sas. FTE includes managers and half of part-time workers. Both wages required unless permanently closed.",
     change[use], [d.loc[use, 3]])

d = rd("AER/ResumeNames")
emit("bm04", "Are Emily and Greg More Employable Than Lakisha and Jamal? A Field Experiment on Labor Market Discrimination",
     "10.1257/0002828042002561", "Marianne Bertrand; Sendhil Mullainathan", 2004, "White-sounding name",
     "Table 1, all sent résumés, difference in callback rates", "100 × callback ~ White-sounding name",
     4870, "3.20", "Table 1, all résumés. https://www.povertyactionlab.org/sites/default/files/research-paper/3%20A%20Field%20Experiment%20on%20Labor%20Market%20Discrimination%20Sep%2004.pdf",
     "AER::ResumeNames. A binary-treatment slope is the difference of means, in percentage points.",
     100 * (d.call == "yes"), [d.ethnicity == "cauc"])

d = rd("AER/GrowthDJ").query("oil == 'no'")
emit("mrw92", "A Contribution to the Empirics of Economic Growth",
     "10.2307/2118477", "N. Gregory Mankiw; David Romer; David N. Weil", 1992, "log(I/GDP)",
     "Table I, unrestricted non-oil sample", "log(GDP85) ~ log(invest/100) + log(popgrowth/100 + 0.05)",
     98, "1.42", "QJE, Table I, first column. https://eml.berkeley.edu/~dromer/papers/MRW_QJE1992.pdf",
     "AER::GrowthDJ. GDP per working-age person; investment and population growth converted from percent.",
     np.log(d.gdp85), [np.log(d.invest/100), np.log(d.popgrowth/100 + .05)])

d = pd.read_stata(fetch("https://raw.githubusercontent.com/QuantEcon/data-lectures/main/lectures/maketable2.dta"))
d = d.loc[d.baseco == 1]
emit("ajr01", "The Colonial Origins of Comparative Development: An Empirical Investigation",
     "10.1257/aer.91.5.1369", "Daron Acemoglu; Simon Johnson; James A. Robinson", 2001,
     "Protection against expropriation", "Table 2, column (2), base sample",
     "log GDP per capita 1995 ~ average protection 1985–1995", 64, "0.52",
     "AER, Table 2(2). https://economics.mit.edu/sites/default/files/publications/colonial-origins-of-comparative-development.pdf",
     "QuantEcon copy of maketable2.dta, baseco = 1. This is the descriptive OLS slope.",
     d.logpgp95, [d.avexpr])

d = pd.read_stata(fetch("https://users.nber.org/~rdehejia/data/nsw.dta"))
assert d.treat.sum() == 297
emit("lalonde86", "Evaluating the Econometric Evaluations of Training Programs with Experimental Data",
     "", "Robert J. LaLonde", 1986, "Assigned to training", "Table 5, unadjusted male experimental comparison",
     "1978 earnings ~ treatment", 722, "886", "LaLonde Table 5, reproduced by Dehejia and Wahba (1999), pp. 1055–56, Table 2A, NSW (1). " + JASA,
     "Dehejia’s nsw.dta release of LaLonde’s full male sample: 297 treated, 425 randomized controls. Earnings in 1982 dollars.",
     d.re78, [d.treat])

nsw = rd("causaldata/nsw_mixtape")
assert nsw.treat.sum() == 185
cps = pd.read_stata(fetch(MIX + "cps_mixtape.dta"))
d = pd.concat([nsw[nsw.treat == 1], cps], ignore_index=True)
emit("dw99", "Causal Effects in Nonexperimental Studies: Reevaluating the Evaluation of Training Programs",
     "10.1080/01621459.1999.10473858", "Rajeev H. Dehejia; Sadek Wahba", 1999, "NSW versus CPS-1",
     "Table 2B, CPS-1, column (3), unadjusted quasi-difference", "1978 earnings ~ NSW treated + 1975 earnings",
     16177, "-78", "JASA, Table 2, panel B, CPS-1 (3), p. 1056. " + JASA,
     "causaldata::nsw_mixtape and Mixtape cps_mixtape.dta. Quasi-difference with an estimated lag coefficient (table note d), with 185 treated and 15,992 nonexperimental controls. The NSW data overlap with the 1986 and 2002 studies.",
     d.re78, [d.treat, d.re75])

emit("dw02", "Propensity Score-Matching Methods for Nonexperimental Causal Studies",
     "10.1162/003465302317331982", "Rajeev H. Dehejia; Sadek Wahba", 2002, "Assigned to training",
     "Table 2, NSW row, experimental difference in means", "1978 earnings ~ treatment",
     445, "1794", "Review of Economics and Statistics, Table 2 and note 8. https://users.nber.org/~rdehejia/papers/matching.pdf",
     "causaldata::nsw_mixtape, 185 treated and 260 randomized controls with 1974 earnings available. Experimental benchmark only; this is a subset of LaLonde’s male sample.",
     nsw.re78, [nsw.treat])

(HERE / "manifest.json").write_text(json.dumps(records, indent=2, ensure_ascii=False) + "\n")
locks.write_text(json.dumps(hashes, indent=2, sort_keys=True) + "\n")
