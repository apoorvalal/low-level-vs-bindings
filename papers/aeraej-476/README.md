# Electoral Accountability and Corruption: Evidence from the Audits of Local Governments

Claudio Ferraz; Frederico Finan (2011) · [DOI: 10.1257/aer.101.4.1274](https://doi.org/10.1257/aer.101.4.1274)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-476) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 9, dconvenios (matching grant indicator), municipality-FE col · headline

**tr_ano2004** (`x0`) · Printed paper or manuscript: **0.132** · absolute tolerance: **0.0005**.

```text
dconvenios ~ first + tr_ano2002 + tr_ano2003 + tr_ano2004 + ano2002 + ano2003 + ano2004 + ano_lpib02 + ano_purb + ano_p_secundario + ano_mun_novo + ano_gini_ipea + ano_pref_masc + ano_pref_idade_tse + ano_pref_escola + ano_p_cad_pref + ano_vereador_eleit + ano_ENLP2000 + ano_comarca | cod_ibge6
```

1,904 design rows from 1,904 source observations. Regressor columns: 18. Fixed-effect dimensions: 1. Unit weights.

Source: Table 9, column 2, receipt of a grant: first-term mayor × election year; N=1,904 (Finan’s posted February 2010 manuscript). https://berkeley-econ.github.io/ffinan-site/papers/published/Finan_Termlimits.pdf#page=45

Separate numerical reference: `0.131943562307027` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 9.74e-15.
The fastest median fit was Native C++ at 0.4305 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 0.131943562307 | 5.6438e-05 | yes | 0.807917 | 0.855583 / 0.807917 / 0.791375 | 0.808750 |
| [PyFixest](fit_pyfixest.py) | 0.131943562307 | 5.6438e-05 | yes | 5.845459 | 5.514250 / 5.845459 / 6.355750 | 1.159459 |
| [Crabbymetrics](fit_crabbymetrics.py) | 0.131943562307 | 5.6438e-05 | yes | 2.323459 | 2.328125 / 2.198583 / 2.323459 | 1.052167 |
| [Native Rust](main.rs) | 0.131943562307 | 5.6438e-05 | yes | 0.743333 | 0.741209 / 0.743333 / 0.761125 | 1.325625 |
| [PyEnsmallen](fit_pyensmallen.py) | 0.131943562307 | 5.6438e-05 | yes | 0.694959 | 0.718583 / 0.694959 / 0.685291 | 1.100208 |
| [Native C++](main.cpp) | 0.131943562307 | 5.6438e-05 | yes | **0.430458** | 0.430458 / 0.426375 / 0.434667 | 1.331375 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 476
.venv/bin/python tools/run.py aeraej-476
```

The runner checks `private/inputs/aeraej-476.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine cpp` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `e0bada9c3d0ccee27c4ab29ba97f3679fba584f5fa281173195a151136fe595b`
