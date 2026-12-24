# Using Geographic Variation in College Proximity to Estimate the Return to Schooling

David Card (1993) · [DOI: 10.3386/w4483](https://doi.org/10.3386/w4483)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#cls-card93) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 2, column (1)

**Education** (`x0`) · Printed paper or manuscript: **0.074** · absolute tolerance: **0.0005**.

```text
lwage ~ educ + exper + I(expersq / 100) + black + south + smsa
```

3,010 design rows from 3,010 source observations. Regressor columns: 7. Fixed-effect dimensions: 0.

wooldridge::card. NLS young men, 1976. OLS column before the IV estimates.

Source: NBER Working Paper 4483, Table 2, row 1. https://davidcard.berkeley.edu/papers/geo_var_schooling.pdf

Separate numerical reference: `0.0740089942005887` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 1.99e-14.
The fastest median fit was Native Rust at 0.0626 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 0.0740089942006 | 8.9942e-06 | yes | 0.434083 | 0.471917 / 0.434083 / 0.419083 | 0.692167 |
| [PyFixest](fit_pyfixest.py) | 0.0740089942006 | 8.9942e-06 | yes | 3.262917 | 3.502667 / 3.262917 / 3.211750 | 0.877292 |
| [Crabbymetrics](fit_crabbymetrics.py) | 0.0740089942006 | 8.9942e-06 | yes | 0.610792 | 0.643292 / 0.610792 / 0.592708 | 0.859375 |
| [Native Rust](main.rs) | 0.0740089942006 | 8.9942e-06 | yes | **0.062625** | 0.065542 / 0.062625 / 0.062584 | 1.107875 |
| [PyEnsmallen](fit_pyensmallen.py) | 0.0740089942006 | 8.9942e-06 | yes | 0.525166 | 0.560000 / 0.525166 / 0.495083 | 0.630167 |
| [Native C++](main.cpp) | 0.0740089942006 | 8.9942e-06 | yes | 0.158084 | 0.161792 / 0.158084 / 0.158084 | 0.649292 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[Public datasets](../../classics/prepare.R) · [R dependencies](../../classics/). See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
(cd classics && Rscript prepare.R)
.venv/bin/python tools/run.py cls-card93
```

The runner checks `private/inputs/cls-card93.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `a358af234559d14da2b26e72c91da12510c6386c8c27bd9ff3b383e65a1fc237`
