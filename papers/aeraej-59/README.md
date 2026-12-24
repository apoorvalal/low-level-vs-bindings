# Awarding Price, Contract Performance, and Bids Screening: Evidence from Procurement Auctions

Francesco Decarolis (2014) · [DOI: 10.1257/app.6.1.108](https://doi.org/10.1257/app.6.1.108)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-59) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 2 · t2a_c1

**fpsb_auction** (`x0`) · Indexed table value: **13.1** · absolute tolerance: **0.05**.

```text
discount ~ fpsb_auction + i(year) | authority_code
```

1,262 design rows from 1,262 source observations. Regressor columns: 7. Fixed-effect dimensions: 1. Unit weights.

Source: DiD Replication Library, aeraej-59, Table 2 · t2a_c1; archived headline value.

Separate numerical reference: `13.0950837365562` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 6.75e-14.
The fastest median fit was Native C++ at 0.0890 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 13.0950837366 | 0.0049163 | yes | 0.346958 | 0.385541 / 0.346958 / 0.326791 | 0.516708 |
| [PyFixest](fit_pyfixest.py) | 13.0950837366 | 0.0049163 | yes | 3.954125 | 4.049875 / 3.931375 / 3.954125 | 0.758416 |
| [Crabbymetrics](fit_crabbymetrics.py) | 13.0950837366 | 0.0049163 | yes | 0.939958 | 0.991542 / 0.939958 / 0.911167 | 0.478792 |
| [Native Rust](main.rs) | 13.0950837366 | 0.0049163 | yes | 0.133542 | 0.140083 / 0.133416 / 0.133542 | 0.501500 |
| [PyEnsmallen](fit_pyensmallen.py) | 13.0950837366 | 0.0049163 | yes | 0.333833 | 0.349791 / 0.333833 / 0.312292 | 0.472208 |
| [Native C++](main.cpp) | 13.0950837366 | 0.0049163 | yes | **0.089000** | 0.094666 / 0.089000 / 0.088334 | 0.296500 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 59
.venv/bin/python tools/run.py aeraej-59
```

The runner checks `private/inputs/aeraej-59.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine cpp` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `ea39dac6ed1d674b6ae62d79aba6f59f04d2445ae88b44f893fbfe10dc5c6993`
