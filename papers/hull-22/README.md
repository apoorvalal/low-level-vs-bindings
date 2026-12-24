# Corruption as a Local Advantage: Evidence from the Indigenization of Nigerian Oil

Rexer (2025) · [DOI: 10.1257/aer.20220528](https://doi.org/10.1257/aer.20220528)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#hull-22) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## S22-P074 · REXER-T6-PA-SECURITY-C3-HOLD

**security-force link** (`x0`) · Printed paper or manuscript: **-3.523** · absolute tolerance: **0.0005**.

```text
Sabotage spills within 15 km ~ security-force link | oil field + year
```

3,183 design rows from 3,183 source observations. Regressor columns: 1. Fixed-effect dimensions: 2.

Source: Main-text Table 6 panel A column 3; Hull archive S22-P074

Separate numerical reference: `-3.523025382704511` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 5.33e-15.
The fastest median fit was Native Rust at 0.2457 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | -3.5230253827 | 2.5383e-05 | yes | 0.699667 | 0.762000 / 0.682709 / 0.699667 | 0.552333 |
| [PyFixest](fit_pyfixest.py) | -3.5230253827 | 2.5383e-05 | yes | 4.107042 | 4.244000 / 4.107042 / 4.022958 | 0.746500 |
| [Crabbymetrics](fit_crabbymetrics.py) | -3.5230253827 | 2.5383e-05 | yes | 1.965083 | 2.063208 / 1.965083 / 1.961083 | 0.894292 |
| [Native Rust](main.rs) | -3.5230253827 | 2.5383e-05 | yes | **0.245708** | 0.260625 / 0.245708 / 0.242125 | 0.928458 |
| [PyEnsmallen](fit_pyensmallen.py) | -3.5230253827 | 2.5383e-05 | yes | 0.784375 | 0.808375 / 0.784375 / 0.695167 | 0.527625 |
| [Native C++](main.cpp) | -3.5230253827 | 2.5383e-05 | yes | 0.290208 | 0.299666 / 0.290208 / 0.288750 | 0.339833 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[Hull extractor](../../hull/extract.py) · requires the [original archive and prepared tables](../../hull/). See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
../.venv/bin/python hull/extract.py
.venv/bin/python tools/run.py hull-22
```

The runner checks `private/inputs/hull-22.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `3d1e935c9a27d3a0cbc34d7eb3cc6154c088a3e0d8bb998e4f2920418896c34f`
