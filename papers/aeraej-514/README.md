# Hometown Ties and the Quality of Government Monitoring: Evidence from Rotation of Chinese Auditors

Jian Chu; Raymond Fisman; Songtao Tan; Yongxiang Wang (2021) · [DOI: 10.1257/app.20190516](https://doi.org/10.1257/app.20190516)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-514) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 3 col · headline

**local_city** (`x0`) · Printed paper or manuscript: **-0.471** · absolute tolerance: **0.0005**.

```text
violate3 ~ local_city + male + age + tenure + tenure2 + edulevel + edufin + fromaud + fromfin + fromsup + fromcitygov + lngdppc + sec + lnpop + lngovrev + govbalance + finv + edu | year + icity
```

2,939 design rows from 2,939 source observations. Regressor columns: 18. Fixed-effect dimensions: 2. Unit weights.

Source: Chu, Fisman, Tan and Wang, author manuscript “Hometown favoritism and the quality of government monitoring,” February 9, 2020, p. 28, Table 3, column (4), “Hometown,” log suspicious expenditures; city and year fixed effects plus auditor and city controls. N = 2,939. https://faculty.marshall.usc.edu/Yongxiang-Wang/Audit_AEJ_r1wtables.pdf

Separate numerical reference: `-0.471465591573793` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 3e-15.
The fastest median fit was Native C++ at 1.5030 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | -0.471465591574 | 0.00046559 | yes | 3.467125 | 3.467125 / 3.500833 / 3.412083 | 0.982583 |
| [PyFixest](fit_pyfixest.py) | -0.471465591574 | 0.00046559 | yes | 6.510750 | 6.527625 / 6.371500 / 6.510750 | 0.966833 |
| [Crabbymetrics](fit_crabbymetrics.py) | -0.471465591574 | 0.00046559 | yes | 8.794916 | 9.110375 / 8.794916 / 8.792542 | 1.023291 |
| [Native Rust](main.rs) | -0.471465591574 | 0.00046559 | yes | 1.846375 | 1.846375 / 1.838000 / 1.846458 | 2.124125 |
| [PyEnsmallen](fit_pyensmallen.py) | -0.471465591574 | 0.00046559 | yes | 3.305958 | 3.305958 / 3.344542 / 3.289542 | 1.327667 |
| [Native C++](main.cpp) | -0.471465591574 | 0.00046559 | yes | **1.502958** | 1.502958 / 1.504917 / 1.494875 | 2.114333 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 514
.venv/bin/python tools/run.py aeraej-514
```

The runner checks `private/inputs/aeraej-514.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine cpp` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `acbabd6d9a703abf11efd021cd75aee5225cd059cb06b77200582fd89cf52421`
