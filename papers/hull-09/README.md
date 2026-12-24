# Vertical Integration, Supplier Behavior, and Quality Upgrading among Exporters

Hansman et al. (2020) · [DOI: 10.1086/708818](https://doi.org/10.1086/708818)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#hull-09) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## S09-P007 · HHLT-T5-PC-C1-TRIPS

**vertical integration** (`x0`) · Printed paper or manuscript: **0.19** · absolute tolerance: **0.005**.

```text
Log trips per fishing season ~ integration | boat + season
```

12,911 design rows from 12,911 source observations; the reference lists 12,992 observations. Regressor columns: 1. Fixed-effect dimensions: 2.

The native sample has 12,911 observations versus 12,992 in the table. This checks the coefficient, not the reported sample count.

Source: Main-text Table 5 panel C; Hull archive S09-P007

Separate numerical reference: `0.1902200386226758` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 1.28e-15.
The fastest median fit was Native Rust at 1.0443 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 0.190220038623 | 0.00022004 | yes | 2.958500 | 2.958500 / 2.982916 / 2.954542 | 1.150583 |
| [PyFixest](fit_pyfixest.py) | 0.190220038623 | 0.00022004 | yes | 6.749250 | 5.919667 / 6.749250 / 6.989667 | 0.949708 |
| [Crabbymetrics](fit_crabbymetrics.py) | 0.190220038623 | 0.00022004 | yes | 20.758625 | 22.189000 / 20.676250 / 20.758625 | 0.905834 |
| [Native Rust](main.rs) | 0.190220038623 | 0.00022004 | yes | **1.044250** | 1.025083 / 1.090083 / 1.044250 | 3.669041 |
| [PyEnsmallen](fit_pyensmallen.py) | 0.190220038623 | 0.00022004 | yes | 3.043958 | 3.029041 / 3.064250 / 3.043958 | 0.909375 |
| [Native C++](main.cpp) | 0.190220038623 | 0.00022004 | yes | 1.703083 | 1.705375 / 1.703083 / 1.696625 | 1.836750 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[Hull extractor](../../hull/extract.py) · requires the [original archive and prepared tables](../../hull/). See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
../.venv/bin/python hull/extract.py
.venv/bin/python tools/run.py hull-09
```

The runner checks `private/inputs/hull-09.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `4c3394ea403e53dddf05a6337e280dbb9c382baf91850822fa1e96776baf47c7`
