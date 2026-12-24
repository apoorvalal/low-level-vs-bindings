# Regulation, Ownership, and Costs: A Historical Perspective from Indian Railways

Dan Bogart; Latika Chaudhary (2012) · [DOI: 10.1257/pol.4.1.28](https://doi.org/10.1257/pol.4.1.28)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-299) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 2 · t2_c4

**state** (`x0`) · High-precision archive value: **-0.0850791** · absolute tolerance: **1e-06**.

```text
lworkexp ~ state + lavg_cfuel + lwage + lpass_1mile + lgood_1mile + lmile_total + lloco_engine + ltotal_vehicles + i(prail_id, year) + factor(year) + factor(prail_id)
```

519 design rows from 519 source observations. Regressor columns: 75. Fixed-effect dimensions: 0. Unit weights.

Source: DiD Replication Library, aeraej-299, Table 2 · t2_c4; archived headline value.

Separate numerical reference: `-0.0850791100114426` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 1.22e-11.
The fastest median fit was Native Rust at 0.5309 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | -0.0850791100291 | 1.0029e-08 | yes | 1.587125 | 1.892083 / 1.587125 / 1.561667 | 1.196042 |
| [PyFixest](fit_pyfixest.py) | -0.0850791100412 | 1.0041e-08 | yes | 9.229875 | 9.017959 / 9.229875 / 9.258458 | 1.282917 |
| [Crabbymetrics](fit_crabbymetrics.py) | -0.0850791100291 | 1.0029e-08 | yes | 3.561167 | 3.519250 / 3.561167 / 3.577000 | 0.851750 |
| [Native Rust](main.rs) | -0.0850791100291 | 1.0029e-08 | yes | **0.530917** | 0.527375 / 0.530917 / 0.538750 | 0.856334 |
| [PyEnsmallen](fit_pyensmallen.py) | -0.085079110029 | 1.0029e-08 | yes | 1.047833 | 1.123250 / 1.047833 / 1.008375 | 1.004041 |
| [Native C++](main.cpp) | -0.085079110029 | 1.0029e-08 | yes | 0.947583 | 0.941542 / 0.954541 / 0.947583 | 0.971833 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 299
.venv/bin/python tools/run.py aeraej-299
```

The runner checks `private/inputs/aeraej-299.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `eef63558fa5b0156d04e2800cff6825fb98c8614bf7872a6714e903cec1bb5a8`
