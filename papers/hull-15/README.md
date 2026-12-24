# Retail Pharmacies and Drug Diversion during the Opioid Epidemic

Janssen and Zhang (2023) · [DOI: 10.1257/aer.20210357](https://doi.org/10.1257/aer.20210357)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#hull-15) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## S15-P002 · RPD-T3-C9-OXYCONTIN

**After** (`x0`) · Printed paper or manuscript: **-14.339** · absolute tolerance: **0.0005**.

```text
OxyContin units ~ After | pharmacy + date
```

355,702 design rows from 5,055,761 source observations. Regressor columns: 1. Fixed-effect dimensions: 2.

5,055,761 pharmacy records compressed by exact date and treatment histories. Each cell is a weighted outcome mean. This preserves the point coefficient but does not reproduce clustered inference.

Source: Table 3, column 9; Hull archive S15-P002

Separate numerical reference: `-14.33888112266459` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 5.15e-14.
The fastest median fit was Native Rust at 28.6949 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | -14.3388811227 | 0.00011888 | yes | 83.161917 | 82.766417 / 83.161917 / 83.568542 | 10.858541 |
| [PyFixest](fit_pyfixest.py) | -14.3388811227 | 0.00011888 | yes | 83.555917 | 84.313958 / 83.555917 / 82.811667 | 9.464250 |
| [Crabbymetrics](fit_crabbymetrics.py) | -14.3388811227 | 0.00011888 | yes | 19094.331375 | 19094.331375 / 18819.731750 / 19470.535208 | 9.610000 |
| [Native Rust](main.rs) | -14.3388811227 | 0.00011888 | yes | **28.694875** | 28.694875 / 28.967833 / 28.450791 | 78.065125 |
| [PyEnsmallen](fit_pyensmallen.py) | -14.3388811227 | 0.00011888 | yes | 83.917584 | 83.917584 / 83.882000 / 85.036625 | 10.300500 |
| [Native C++](main.cpp) | -14.3388811227 | 0.00011888 | yes | 55.026709 | 55.152375 / 55.020833 / 55.026709 | 37.765083 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[Hull extractor](../../hull/extract.py) · requires the [original archive and prepared tables](../../hull/). See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
../.venv/bin/python hull/extract.py
.venv/bin/python tools/run.py hull-15
```

The runner checks `private/inputs/hull-15.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `516c79d6ffc2452f933a06b8ae7695870fbe90835b4cd7051da2070fe4880d8b`
