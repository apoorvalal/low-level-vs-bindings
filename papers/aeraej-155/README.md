# Demand and Supply of Infrequent Payments as a Commitment Device: Evidence from Kenya

Lorenzo Casaburi; Rocco Macchiavello (2019) · [DOI: 10.1257/aer.20180281](https://doi.org/10.1257/aer.20180281)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-155) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 3 · t3_c2_postM

**post_M** (`x0`) · Indexed table value: **0.128** · absolute tolerance: **0.0005**.

```text
kg_pm ~ post_M + post_F + post + i(day, ref = 1) | pid
```

2,388 design rows from 2,388 source observations. Regressor columns: 7. Fixed-effect dimensions: 1. Unit weights.

Source: DiD Replication Library, aeraej-155, Table 3 · t3_c2_postM; archived headline value.

Separate numerical reference: `0.12770270200463` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 1.86e-15.
The fastest median fit was Native C++ at 0.1754 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 0.127702702005 | 0.0002973 | yes | 0.502042 | 0.544292 / 0.502042 / 0.483333 | 0.511417 |
| [PyFixest](fit_pyfixest.py) | 0.127702702005 | 0.0002973 | yes | 4.140625 | 4.140625 / 4.244125 / 4.071417 | 0.542125 |
| [Crabbymetrics](fit_crabbymetrics.py) | 0.127702702005 | 0.0002973 | yes | 0.918667 | 0.913834 / 0.935208 / 0.918667 | 0.525584 |
| [Native Rust](main.rs) | 0.127702702005 | 0.0002973 | yes | 0.315000 | 0.309875 / 0.353958 / 0.315000 | 0.858916 |
| [PyEnsmallen](fit_pyensmallen.py) | 0.127702702005 | 0.0002973 | yes | 0.500958 | 0.532167 / 0.500958 / 0.485792 | 0.803542 |
| [Native C++](main.cpp) | 0.127702702005 | 0.0002973 | yes | **0.175375** | 0.202792 / 0.175375 / 0.172875 | 0.457208 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 155
.venv/bin/python tools/run.py aeraej-155
```

The runner checks `private/inputs/aeraej-155.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine cpp` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `64f587c6e034d7efde480edfc20b802911c561ffebb4e7c69113b7f26af89e6d`
