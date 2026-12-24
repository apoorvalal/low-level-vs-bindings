# Limited Insurance within the Household: Evidence from a Field Experiment in Kenya

Jonathan Robinson (2012) · [DOI: 10.1257/app.4.4.140](https://doi.org/10.1257/app.4.4.140)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-603) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 3, men subsample (gender==1), total expenditures col · headline

**receive_shock_resp_150** (`x0`) · Printed paper or manuscript: **0.190** · absolute tolerance: **0.0005**.

```text
expend_total_you_resp ~ receive_shock_resp_150 + receive_shock_sp_150 + week1 + week2 + week3 + week4 + week5 + week6 + week7 + week8 + week9 + week10 + week11 + week12 + week13 + week14 | id
```

898 design rows from 898 source observations. Regressor columns: 15. Fixed-effect dimensions: 1. Unit weights.

Source: Table 3, panel A, column 1: male respondent’s experimental income shock on total expenditure, N=898 (AEJ: Applied Economics). https://drive.google.com/file/d/18cOR1NsKbDRim3LuA1PubwT9C_7a37F6/view?usp=drive_link

Separate numerical reference: `0.190416253847963` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 2.36e-15.
The fastest median fit was Native C++ at 0.1504 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 0.190416253848 | 0.00041625 | yes | 0.499250 | 0.526292 / 0.499250 / 0.485291 | 0.609542 |
| [PyFixest](fit_pyfixest.py) | 0.190416253848 | 0.00041625 | yes | 5.600041 | 5.542625 / 5.621083 / 5.600041 | 0.501084 |
| [Crabbymetrics](fit_crabbymetrics.py) | 0.190416253848 | 0.00041625 | yes | 1.101667 | 1.243042 / 1.101667 / 1.063416 | 0.715917 |
| [Native Rust](main.rs) | 0.190416253848 | 0.00041625 | yes | 0.294167 | 0.295458 / 0.294167 / 0.283875 | 0.521958 |
| [PyEnsmallen](fit_pyensmallen.py) | 0.190416253848 | 0.00041625 | yes | 0.400833 | 0.423750 / 0.400833 / 0.380417 | 0.726750 |
| [Native C++](main.cpp) | 0.190416253848 | 0.00041625 | yes | **0.150416** | 0.155875 / 0.149791 / 0.150416 | 0.346375 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 603
.venv/bin/python tools/run.py aeraej-603
```

The runner checks `private/inputs/aeraej-603.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine cpp` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `fafccbacd6501e027fdc6150616a4aa8bea7b5f66f12c057440c2a5122ddd0f9`
