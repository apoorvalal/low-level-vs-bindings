# Only One Tree from Each Seed? Environmental Effectiveness and Poverty Alleviation in Mexico's Payments for Ecosystem Services Program

Jennifer M. Alix-Garcia; Katharine R. E. Sims; Patricia Yañez-Pagans (2015) · [DOI: 10.1257/pol.20130139](https://doi.org/10.1257/pol.20130139)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-181) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 4 · t4_c1

**recipL** (`x0`) · High-precision archive value: **0.1863160869** · absolute tolerance: **1e-06**.

```text
mndvi ~ recipL + lndry + lnfull + st_dev_rf + hurricane | id + year + year^state
```

196,164 design rows from 196,164 source observations. Regressor columns: 5. Fixed-effect dimensions: 3. Unit weights.

Source: DiD Replication Library, aeraej-181, Table 4 · t4_c1; archived headline value.

Separate numerical reference: `0.186316086911316` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 1.17e-14.
The fastest median fit was Native C++ at 22.7776 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 0.186316086911 | 1.1317e-11 | yes | 31.717833 | 31.717833 / 31.819500 / 31.669334 | 11.654667 |
| [PyFixest](fit_pyfixest.py) | 0.186316086911 | 1.1317e-11 | yes | 43.796500 | 43.796500 / 44.449375 / 43.787916 | 10.098667 |
| [Crabbymetrics](fit_crabbymetrics.py) | 0.186316086911 | 1.1321e-11 | yes | 2548.784709 | 2548.784709 / 2399.757708 / 2631.778834 | 9.227708 |
| [Native Rust](main.rs) | 0.186316086911 | 1.1325e-11 | yes | 29.140958 | 29.193125 / 29.140958 / 29.059917 | 69.994875 |
| [PyEnsmallen](fit_pyensmallen.py) | 0.186316086911 | 1.1318e-11 | yes | 32.029958 | 32.075667 / 32.029958 / 32.015083 | 10.373667 |
| [Native C++](main.cpp) | 0.186316086911 | 1.1313e-11 | yes | **22.777625** | 22.809583 / 22.777625 / 22.736542 | 62.833084 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 181
.venv/bin/python tools/run.py aeraej-181
```

The runner checks `private/inputs/aeraej-181.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine cpp` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `98dc37ab08ab6eda3699b88a592ee4dadbfaef816c962215492ecaf1a2556b7c`
