# The Impact of Insurance Provision on Household Production and Financial Decisions

Jing Cai (2016) · [DOI: 10.1257/pol.20130371](https://doi.org/10.1257/pol.20130371)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-33) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 4 · t4_c3

**inter1** (`x0`) · Printed paper or manuscript: **0.840** · absolute tolerance: **0.0005**.

```text
area_tob ~ policy2 + treatment + inter1 + hhsize + educ_scale + age | year_f
```

31,183 design rows from 31,183 source observations. Regressor columns: 5. Fixed-effect dimensions: 1. Unit weights.

Source: Cai (2016), AEJ: Economic Policy 8(2), journal version, p. 64, Table 4, column (3), After × Insurance, tobacco area (mu), N = 31,183. https://drive.google.com/file/d/0BwEEoVDOYv11bEV2WDVRN3NkNG8/view

Separate numerical reference: `0.839778962874486` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 8.16e-13.
The fastest median fit was Native C++ at 1.6711 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 0.839778962875 | 0.00022104 | yes | 2.099959 | 2.110042 / 2.099959 / 2.088500 | 2.178958 |
| [PyFixest](fit_pyfixest.py) | 0.839778962875 | 0.00022104 | yes | 7.580458 | 7.546417 / 7.710292 / 7.580458 | 2.440625 |
| [Crabbymetrics](fit_crabbymetrics.py) | 0.839778962874 | 0.00022104 | yes | 11.115542 | 10.613000 / 11.115542 / 11.337750 | 2.205625 |
| [Native Rust](main.rs) | 0.839778962875 | 0.00022104 | yes | 2.778166 | 2.744250 / 2.818333 / 2.778166 | 8.491792 |
| [PyEnsmallen](fit_pyensmallen.py) | 0.839778962875 | 0.00022104 | yes | 2.685375 | 3.028708 / 2.685375 / 2.585375 | 2.474334 |
| [Native C++](main.cpp) | 0.839778962875 | 0.00022104 | yes | **1.671125** | 1.716667 / 1.671125 / 1.641000 | 4.317875 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 33
.venv/bin/python tools/run.py aeraej-33
```

The runner checks `private/inputs/aeraej-33.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine cpp` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `77e41ac124087896391bbff35a9d13db5c7957863a5d9d76412fbed9bbb81521`
