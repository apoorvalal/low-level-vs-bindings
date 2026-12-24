# Do Powerful Politicians Really Cause Corporate Downsizing?

Snyder and Welch (2017) · [DOI: 10.1086/694204](https://doi.org/10.1086/694204)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#hull-02) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## S02-P001 · AM005-P2587-T2-CAPEX-ACTUAL

**shock_top1chaironly** (`x0`) · Printed paper or manuscript: **-0.0122** · absolute tolerance: **5e-05**.

```text
capex_scaled ~ shock_top1chaironly | firm + year
```

168,975 design rows from 168,975 source observations. Regressor columns: 1. Fixed-effect dimensions: 2.

Source: Main-text Table 2, Capital expenditures no-controls row, actual CCM start in year 0 column, printed p. 2229; Hull archive S02-P001

Separate numerical reference: `-0.012170233907959608` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 3.05e-16.
The fastest median fit was Native Rust at 22.5278 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | -0.012170233908 | 2.9766e-05 | yes | 130.655000 | 131.443542 / 130.655000 / 130.419750 | 8.410167 |
| [PyFixest](fit_pyfixest.py) | -0.012170233908 | 2.9766e-05 | yes | 98.887250 | 98.887250 / 98.500125 / 102.938125 | 7.099833 |
| [Crabbymetrics](fit_crabbymetrics.py) | -0.012170233908 | 2.9766e-05 | yes | 1378.548958 | 1378.548958 / 1410.666959 / 1330.177750 | 6.524458 |
| [Native Rust](main.rs) | -0.012170233908 | 2.9766e-05 | yes | **22.527791** | 22.527791 / 22.237292 / 22.690958 | 45.873625 |
| [PyEnsmallen](fit_pyensmallen.py) | -0.012170233908 | 2.9766e-05 | yes | 132.461917 | 132.461917 / 133.709959 / 131.611625 | 10.308666 |
| [Native C++](main.cpp) | -0.012170233908 | 2.9766e-05 | yes | 80.597291 | 79.804667 / 80.865917 / 80.597291 | 24.133542 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[Hull extractor](../../hull/extract.py) · requires the [original archive and prepared tables](../../hull/). See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
../.venv/bin/python hull/extract.py
.venv/bin/python tools/run.py hull-02
```

The runner checks `private/inputs/hull-02.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `abe7f138e2f8ed9385b1e52c0646456a2218be0011f25b1c242f661fade0272f`
