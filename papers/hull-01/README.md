# Curriculum and Ideology

Cantoni et al. (2017) · [DOI: 10.1086/690951](https://doi.org/10.1086/690951)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#hull-01) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## S01-P013 · CI-T3-A01-ORIG

**new curriculum** (`x0`) · Printed paper or manuscript: **0.127** · absolute tolerance: **0.0005**.

```text
Central-government trust ~ new curriculum | province + entry cohort
```

1,767 design rows from 1,767 source observations. Regressor columns: 1. Fixed-effect dimensions: 2.

Source: Table 3, panel A, row 1 ("Trust: central government"), accepted-manuscript p. 46; Hull archive S01-P013

Separate numerical reference: `0.1266941771408332` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 3.05e-16.
The fastest median fit was Native Rust at 0.1135 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 0.126694177141 | 0.00030582 | yes | 0.530958 | 0.557625 / 0.530958 / 0.523750 | 0.650625 |
| [PyFixest](fit_pyfixest.py) | 0.126694177141 | 0.00030582 | yes | 3.650833 | 3.923292 / 3.650833 / 3.563000 | 0.645459 |
| [Crabbymetrics](fit_crabbymetrics.py) | 0.126694177141 | 0.00030582 | yes | 1.427208 | 1.449375 / 1.427208 / 1.405792 | 0.402042 |
| [Native Rust](main.rs) | 0.126694177141 | 0.00030582 | yes | **0.113542** | 0.115416 / 0.113542 / 0.112416 | 0.460292 |
| [PyEnsmallen](fit_pyensmallen.py) | 0.126694177141 | 0.00030582 | yes | 0.529750 | 0.546583 / 0.529750 / 0.523334 | 0.402667 |
| [Native C++](main.cpp) | 0.126694177141 | 0.00030582 | yes | 0.222583 | 0.226708 / 0.220416 / 0.222583 | 0.162208 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[Hull extractor](../../hull/extract.py) · requires the [original archive and prepared tables](../../hull/). See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
../.venv/bin/python hull/extract.py
.venv/bin/python tools/run.py hull-01
```

The runner checks `private/inputs/hull-01.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `6a6e222b0c24e5849158ff9eb9f65940e1dfa527a8fc7594fdffff87b0851e84`
