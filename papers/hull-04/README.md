# Market Integration, Demand, and the Growth of Firms: Evidence from a Natural Experiment in India

Jensen and Miller (2018) · [DOI: 10.1257/aer.20161965](https://doi.org/10.1257/aer.20161965)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#hull-04) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## S04-P001 · MI-T4-C1

**Phone** (`x0`) · Printed paper or manuscript: **0.000896** · absolute tolerance: **5e-07**.

```text
Auditor assessment ~ Phone | firm + round
```

1,524 design rows from 1,524 source observations. Regressor columns: 1. Fixed-effect dimensions: 2.

Source: Table 4 column 1; Hull archive S04-P001

Separate numerical reference: `0.0008964973412222` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 2.1e-17.
The fastest median fit was Native Rust at 0.1187 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 0.00089649734122 | 4.9734e-07 | yes | 0.554875 | 0.588542 / 0.554875 / 0.544042 | 0.633834 |
| [PyFixest](fit_pyfixest.py) | 0.00089649734122 | 4.9734e-07 | yes | 3.742292 | 3.752666 / 3.742292 / 3.547250 | 0.418416 |
| [Crabbymetrics](fit_crabbymetrics.py) | 0.00089649734122 | 4.9734e-07 | yes | 0.993666 | 1.149250 / 0.993666 / 0.967541 | 0.450875 |
| [Native Rust](main.rs) | 0.00089649734122 | 4.9734e-07 | yes | **0.118708** | 0.121875 / 0.118708 / 0.115542 | 0.457500 |
| [PyEnsmallen](fit_pyensmallen.py) | 0.00089649734122 | 4.9734e-07 | yes | 0.617750 | 0.648291 / 0.617750 / 0.599667 | 0.426250 |
| [Native C++](main.cpp) | 0.00089649734122 | 4.9734e-07 | yes | 0.192292 | 0.192292 / 0.192292 / 0.192709 | 0.164709 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[Hull extractor](../../hull/extract.py) · requires the [original archive and prepared tables](../../hull/). See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
../.venv/bin/python hull/extract.py
.venv/bin/python tools/run.py hull-04
```

The runner checks `private/inputs/hull-04.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `47cbdf87c906284498239e1aff4517ab46357d47182fda09c84258876b1efe46`
