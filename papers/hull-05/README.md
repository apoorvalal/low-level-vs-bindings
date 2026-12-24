# Do Government Audits Reduce Corruption? Estimating the Impacts of Exposing Corrupt Politicians

Avis et al. (2018) · [DOI: 10.1086/699209](https://doi.org/10.1086/699209)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#hull-05) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## S05-P001 · AUDITS-T4-C1-CRACKDOWN

**daudited** (`x0`) · Printed paper or manuscript: **0.00139** · absolute tolerance: **5e-06**.

```text
Police crackdown ~ daudited | municipality + year
```

70,902 design rows from 70,902 source observations. Regressor columns: 1. Fixed-effect dimensions: 2.

Source: Main-text Equation (17), Table 4 column 1 (headline component); Hull archive S05-P001

Separate numerical reference: `0.0013853665464598` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 2.06e-16.
The fastest median fit was Native C++ at 2.4311 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 0.00138536654646 | 4.6335e-06 | yes | 2.835958 | 2.835958 / 2.828208 / 2.868125 | 2.869209 |
| [PyFixest](fit_pyfixest.py) | 0.00138536654646 | 4.6335e-06 | yes | 10.735292 | 10.209667 / 10.839041 / 10.735292 | 2.923208 |
| [Crabbymetrics](fit_crabbymetrics.py) | 0.00138536654646 | 4.6335e-06 | yes | 24.926042 | 22.939750 / 24.926042 / 24.966333 | 2.934500 |
| [Native Rust](main.rs) | 0.00138536654646 | 4.6335e-06 | yes | 3.291000 | 3.314334 / 3.260334 / 3.291000 | 15.156917 |
| [PyEnsmallen](fit_pyensmallen.py) | 0.00138536654646 | 4.6335e-06 | yes | 3.133292 | 3.150208 / 3.133292 / 3.124125 | 2.969250 |
| [Native C++](main.cpp) | 0.00138536654646 | 4.6335e-06 | yes | **2.431084** | 2.455792 / 2.431084 / 2.376959 | 6.578584 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[Hull extractor](../../hull/extract.py) · requires the [original archive and prepared tables](../../hull/). See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
../.venv/bin/python hull/extract.py
.venv/bin/python tools/run.py hull-05
```

The runner checks `private/inputs/hull-05.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine cpp` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `4e0abac7380d91b5144a64d59723390f8262bbab508706f54ab3ba4ec16b1364`
