# The Gift of a Lifetime: The Hospital, Modern Medicine, and Mortality

Hollingsworth et al. (2024) · [DOI: 10.1257/aer.20230008](https://doi.org/10.1257/aer.20230008)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#hull-16) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## S16-P008 · GIFT-F5A-POOL

**hospital support** (`x0`) · High-precision archive value: **-10.042645** · absolute tolerance: **1.0042645e-05**.

```text
Infant mortality, % of untreated mean ~ support | county + year; births as weights
```

2,100 design rows from 2,100 source observations. Regressor columns: 1. Fixed-effect dimensions: 2.

The reference is the published figure’s saved source coordinate from sr_output_vary_spec.txt, not a number transcribed from the graphic. Birth-weighted percent of the untreated mean.

Source: Figure 5(a), pooled infant mortality, OLS row; Hull archive S16-P008 https://raw.githubusercontent.com/hollina/duke-replication/main/analysis/output/sr_output_vary_spec.txt

Separate numerical reference: `-10.0426447652124` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 1.95e-14.
The fastest median fit was Native Rust at 0.1226 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | -10.0426447652 | 2.3479e-07 | yes | 0.433083 | 0.463833 / 0.433083 / 0.424166 | 0.707583 |
| [PyFixest](fit_pyfixest.py) | -10.0426447652 | 2.3479e-07 | yes | 3.787541 | 3.787541 / 3.792042 / 3.721750 | 0.429334 |
| [Crabbymetrics](fit_crabbymetrics.py) | -10.0426447652 | 2.3479e-07 | yes | 2.013375 | 2.013375 / 1.962292 / 2.124959 | 0.447541 |
| [Native Rust](main.rs) | -10.0426447652 | 2.3479e-07 | yes | **0.122625** | 0.131417 / 0.122625 / 0.121083 | 0.631167 |
| [PyEnsmallen](fit_pyensmallen.py) | -10.0426447652 | 2.3479e-07 | yes | 0.431041 | 0.496625 / 0.431041 / 0.422791 | 0.481666 |
| [Native C++](main.cpp) | -10.0426447652 | 2.3479e-07 | yes | 0.149375 | 0.149375 / 0.154208 / 0.145750 | 0.313167 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[Hull extractor](../../hull/extract.py) · requires the [original archive and prepared tables](../../hull/). See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
../.venv/bin/python hull/extract.py
.venv/bin/python tools/run.py hull-16
```

The runner checks `private/inputs/hull-16.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `a417fde62e813fd413dd332abdf1af47a511b85016c9c9187f89afff5172638b`
