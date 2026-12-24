# The Real State: Inside the Congo’s Traffic Police Agency

Sánchez de la Sierra et al. (2024) · [DOI: 10.1257/aer.20220908](https://doi.org/10.1257/aer.20220908)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#hull-19) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## S19-P001 · AM005-P2882-T3C-C1

**itt_quota** (`x0`) · Printed paper or manuscript: **-0.156** · absolute tolerance: **0.0005**.

```text
num_accident ~ itt_quota | intersection + day
```

332 design rows from 332 source observations. Regressor columns: 1. Fixed-effect dimensions: 2.

Source: Table 3, panel C, column 1; Hull archive S19-P001

Separate numerical reference: `-0.1564324204441585` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 2.22e-16.
The fastest median fit was Native Rust at 0.0353 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | -0.156432420444 | 0.00043242 | yes | 0.352458 | 0.378167 / 0.352458 / 0.344084 | 0.375792 |
| [PyFixest](fit_pyfixest.py) | -0.156432420444 | 0.00043242 | yes | 3.243792 | 3.504125 / 3.229416 / 3.243792 | 0.558500 |
| [Crabbymetrics](fit_crabbymetrics.py) | -0.156432420444 | 0.00043242 | yes | 0.307750 | 0.347459 / 0.307750 / 0.298708 | 0.411042 |
| [Native Rust](main.rs) | -0.156432420444 | 0.00043242 | yes | **0.035250** | 0.037292 / 0.035250 / 0.032417 | 0.129500 |
| [PyEnsmallen](fit_pyensmallen.py) | -0.156432420444 | 0.00043242 | yes | 0.336542 | 0.356750 / 0.336542 / 0.328667 | 0.402375 |
| [Native C++](main.cpp) | -0.156432420444 | 0.00043242 | yes | 0.053583 | 0.057666 / 0.052833 / 0.053583 | 0.059709 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[Hull extractor](../../hull/extract.py) · requires the [original archive and prepared tables](../../hull/). See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
../.venv/bin/python hull/extract.py
.venv/bin/python tools/run.py hull-19
```

The runner checks `private/inputs/hull-19.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `e657f53e376ba64a7cc6d8c92550814e46f06503ae6fd9e5b9daaee360c71659`
