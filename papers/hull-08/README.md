# Copyrights and Creativity: Evidence from Italian Opera in the Napoleonic Age

Giorcelli and Moser (2020) · [DOI: 10.1086/710534](https://doi.org/10.1086/710534)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#hull-08) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## S08-P001 · C95FF064-T6-C1-ALL-OPERAS-OLS

**copyright protection** (`x0`) · Printed paper or manuscript: **2.579** · absolute tolerance: **0.0005**.

```text
All operas ~ 0 + copyright protection + 7 state and 130 year indicators
```

1,048 design rows from 1,048 source observations. Regressor columns: 138. Fixed-effect dimensions: 0.

Literal no-constant design: omit state 1 and year 1770. Absorbing two unrestricted effects would change this coefficient.

Source: Table 6, column 1; Hull archive S08-P001

Separate numerical reference: `2.578515355491751` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 3.47e-13.
The fastest median fit was PyEnsmallen at 3.1879 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 2.57851535549 | 0.00048464 | yes | 5.251209 | 5.251209 / 5.283750 / 5.229916 | 1.800458 |
| [PyFixest](fit_pyfixest.py) | 2.57851535549 | 0.00048464 | yes | 16.406583 | 16.406583 / 16.128917 / 16.662500 | 2.084125 |
| [Crabbymetrics](fit_crabbymetrics.py) | 2.57851535549 | 0.00048464 | yes | 76.529500 | 76.602500 / 75.984334 / 76.529500 | 1.616458 |
| [Native Rust](main.rs) | 2.57851535549 | 0.00048464 | yes | 3.874167 | 3.874167 / 3.844334 / 3.890084 | 2.458875 |
| [PyEnsmallen](fit_pyensmallen.py) | 2.57851535549 | 0.00048464 | yes | **3.187875** | 3.249375 / 3.187875 / 3.120708 | 1.750000 |
| [Native C++](main.cpp) | 2.57851535549 | 0.00048464 | yes | 4.701584 | 4.713584 / 4.701584 / 4.688458 | 2.610125 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[Hull extractor](../../hull/extract.py) · requires the [original archive and prepared tables](../../hull/). See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
../.venv/bin/python hull/extract.py
.venv/bin/python tools/run.py hull-08
```

The runner checks `private/inputs/hull-08.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine pyensmallen` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `8415270e0f41f91c606df72fff76d59e4fa09df6e918717a68e14b044018e251`
