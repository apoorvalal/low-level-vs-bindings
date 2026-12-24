# The Rise and Fall of Local Elections in China

Martinez-Bravo et al. (2022) · [DOI: 10.1257/aer.20181249](https://doi.org/10.1257/aer.20181249)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#hull-12) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## S12-P001 · LOCAL-ELECTIONS-T5-C3-LAND-EXPROPRIATION

**post first election** (`x0`) · Printed paper or manuscript: **-0.008** · absolute tolerance: **0.0005**.

```text
Land expropriation ~ post first election | village + province × year
```

4,340 design rows from 4,340 source observations. Regressor columns: 1. Fixed-effect dimensions: 2.

Source: Main-text Equation (1), Table 5 column 3, panel E; Hull archive S12-P001

Separate numerical reference: `-0.0080797665670078` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 3.3e-17.
The fastest median fit was Native C++ at 0.1498 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | -0.00807976656701 | 7.9767e-05 | yes | 0.343792 | 0.378667 / 0.343792 / 0.330750 | 0.556167 |
| [PyFixest](fit_pyfixest.py) | -0.00807976656701 | 7.9767e-05 | yes | 3.696541 | 3.755375 / 3.696541 / 3.604500 | 0.474709 |
| [Crabbymetrics](fit_crabbymetrics.py) | -0.00807976656701 | 7.9767e-05 | yes | 2.366167 | 2.388625 / 2.366167 / 2.342500 | 0.506958 |
| [Native Rust](main.rs) | -0.00807976656701 | 7.9767e-05 | yes | 0.453542 | 0.475375 / 0.453542 / 0.453541 | 1.259209 |
| [PyEnsmallen](fit_pyensmallen.py) | -0.00807976656701 | 7.9767e-05 | yes | 0.350791 | 0.372250 / 0.350791 / 0.346875 | 0.708333 |
| [Native C++](main.cpp) | -0.00807976656701 | 7.9767e-05 | yes | **0.149833** | 0.149833 / 0.159625 / 0.147709 | 0.401584 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[Hull extractor](../../hull/extract.py) · requires the [original archive and prepared tables](../../hull/). See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
../.venv/bin/python hull/extract.py
.venv/bin/python tools/run.py hull-12
```

The runner checks `private/inputs/hull-12.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine cpp` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `14f6fabccd760ee7dbb9b1b46afdf35086f3b1a9c1c8c85c4f9b0a705d62895b`
