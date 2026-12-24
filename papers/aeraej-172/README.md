# The Impact of Shrouded Fees: Evidence from a Natural Experiment in the Indian Mutual Funds Market

Santosh Anagol; Hugh Hoikwang Kim (2012) · [DOI: 10.1257/aer.102.1.576](https://doi.org/10.1257/aer.102.1.576)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-172) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 3 · t3_c1_starts_full_ols

**closed_regime2** (`x0`) · High-precision archive value: **2.00932400932401** · absolute tolerance: **2.009324e-06**.

```text
starts ~ time_trend + relreturn + relreturn3 + regime2 + regime3 + closed + closed_regime2 + closed_regime3
```

240 design rows from 240 source observations. Regressor columns: 9. Fixed-effect dimensions: 0. Unit weights.

Source: DiD Replication Library, aeraej-172, Table 3 · t3_c1_starts_full_ols; archived headline value.

Separate numerical reference: `2.00932400932401` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 8.88e-15.
The fastest median fit was Native Rust at 0.0071 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 2.00932400932 | 2.2204e-15 | yes | 0.212542 | 0.244625 / 0.212542 / 0.205875 | 0.473958 |
| [PyFixest](fit_pyfixest.py) | 2.00932400932 | 4.4409e-16 | yes | 2.857583 | 2.922541 / 2.857583 / 2.815542 | 0.427125 |
| [Crabbymetrics](fit_crabbymetrics.py) | 2.00932400932 | 1.3323e-15 | yes | 0.168458 | 0.185459 / 0.168458 / 0.160833 | 0.612292 |
| [Native Rust](main.rs) | 2.00932400932 | 8.8818e-16 | yes | **0.007125** | 0.007875 / 0.007125 / 0.007000 | 0.149250 |
| [PyEnsmallen](fit_pyensmallen.py) | 2.00932400932 | 3.5527e-15 | yes | 0.178583 | 0.200500 / 0.178583 / 0.170125 | 0.394708 |
| [Native C++](main.cpp) | 2.00932400932 | 5.3291e-15 | yes | 0.015125 | 0.017875 / 0.015125 / 0.014833 | 0.108708 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 172
.venv/bin/python tools/run.py aeraej-172
```

The runner checks `private/inputs/aeraej-172.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `637422534ab71b4e276acf698a69db1ab0f37e5a636eccc566c55fe2e3275eb4`
