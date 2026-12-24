# Reconciliation Narratives: The Birth of a Nation after the US Civil War

Esposito et al. (2023) · [DOI: 10.1257/aer.20210413](https://doi.org/10.1257/aer.20210413)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#hull-14) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## S14-P001 · BON-T4-PA-C1

**film exposure** (`x0`) · Printed paper or manuscript: **0.041** · absolute tolerance: **0.0005**.

```text
Any Navy enlistment ~ film exposure | county + month
```

62,968 design rows from 62,968 source observations. Regressor columns: 1. Fixed-effect dimensions: 2.

Source: Equation (1); main-text Table 4 panel A column 1; Hull archive S14-P001

Separate numerical reference: `0.0410527838164574` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 7.22e-16.
The fastest median fit was Native C++ at 2.0695 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 0.0410527838165 | 5.2784e-05 | yes | 2.765125 | 2.789958 / 2.738125 / 2.765125 | 2.732750 |
| [PyFixest](fit_pyfixest.py) | 0.0410527838165 | 5.2784e-05 | yes | 9.754833 | 9.754833 / 10.013916 / 9.693625 | 2.534208 |
| [Crabbymetrics](fit_crabbymetrics.py) | 0.0410527838165 | 5.2784e-05 | yes | 18.160583 | 18.160583 / 17.463708 / 18.479708 | 2.913375 |
| [Native Rust](main.rs) | 0.0410527838165 | 5.2784e-05 | yes | 2.552000 | 2.571750 / 2.342875 / 2.552000 | 13.563167 |
| [PyEnsmallen](fit_pyensmallen.py) | 0.0410527838165 | 5.2784e-05 | yes | 3.108542 | 3.173542 / 3.108542 / 3.080875 | 2.740208 |
| [Native C++](main.cpp) | 0.0410527838165 | 5.2784e-05 | yes | **2.069500** | 2.114208 / 2.069500 / 2.056042 | 5.346875 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[Hull extractor](../../hull/extract.py) · requires the [original archive and prepared tables](../../hull/). See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
../.venv/bin/python hull/extract.py
.venv/bin/python tools/run.py hull-14
```

The runner checks `private/inputs/hull-14.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine cpp` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `be2a5813841bd7460599a5045843ed5212bf34a7252aa35a7087d97334d6e017`
