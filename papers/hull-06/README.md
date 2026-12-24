# Railroads of the Raj: Estimating the Impact of Transportation Infrastructure

Donaldson (2018) · [DOI: 10.1257/aer.20101199](https://doi.org/10.1257/aer.20101199)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#hull-06) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## S06-P001 · RRR-T4-C1-REAL-INCOME

**railroad access** (`x0`) · Printed paper or manuscript: **0.164** · absolute tolerance: **0.0005**.

```text
Log real agricultural income/acre ~ railroad access | district + year
```

7,086 design rows from 7,086 source observations. Regressor columns: 1. Fixed-effect dimensions: 2.

Source: Equation (16); main-text Table 4 column 1; published page 924; Hull archive S06-P001

Separate numerical reference: `0.1635571203026232` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 3.89e-16.
The fastest median fit was Native Rust at 0.5335 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 0.163557120303 | 0.00044288 | yes | 1.652000 | 1.652000 / 1.646875 / 1.665583 | 0.634792 |
| [PyFixest](fit_pyfixest.py) | 0.163557120303 | 0.00044288 | yes | 4.782375 | 4.790750 / 4.782375 / 4.695709 | 0.875417 |
| [Crabbymetrics](fit_crabbymetrics.py) | 0.163557120303 | 0.00044288 | yes | 5.201375 | 5.326834 / 5.201375 / 5.182208 | 0.937875 |
| [Native Rust](main.rs) | 0.163557120303 | 0.00044288 | yes | **0.533500** | 0.537750 / 0.517459 / 0.533500 | 1.930084 |
| [PyEnsmallen](fit_pyensmallen.py) | 0.163557120303 | 0.00044288 | yes | 1.703500 | 1.719375 / 1.693125 / 1.703500 | 0.644667 |
| [Native C++](main.cpp) | 0.163557120303 | 0.00044288 | yes | 0.872000 | 0.872000 / 0.871208 / 0.888125 | 0.965083 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[Hull extractor](../../hull/extract.py) · requires the [original archive and prepared tables](../../hull/). See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
../.venv/bin/python hull/extract.py
.venv/bin/python tools/run.py hull-06
```

The runner checks `private/inputs/hull-06.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `a569ffcd8e2041c641094e8135c90d337f9b4cdc9f0dbffd1ad8988d4b889f4a`
