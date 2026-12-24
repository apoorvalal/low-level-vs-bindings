# The Economics of Rights: Does the Right to Counsel Increase Crime?

Itai Ater; Yehonatan Givati; Oren Rigbi (2017) · [DOI: 10.1257/pol.20160027](https://doi.org/10.1257/pol.20160027)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-105) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 7 · t7_c1

**public_defender** (`x0`) · Indexed table value: **0.033** · absolute tolerance: **0.0005**.

```text
log_crime ~ public_defender | week_year + district
```

2,496 design rows from 2,496 source observations. Regressor columns: 1. Fixed-effect dimensions: 2. Unit weights.

Source: DiD Replication Library, aeraej-105, Table 7 · t7_c1; archived headline value.

Separate numerical reference: `0.0329725224646881` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 1.39e-16.
The fastest median fit was Native C++ at 0.0993 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 0.0329725224647 | 2.7478e-05 | yes | 0.342417 | 0.383000 / 0.342417 / 0.341458 | 0.767958 |
| [PyFixest](fit_pyfixest.py) | 0.0329725224647 | 2.7478e-05 | yes | 4.670333 | 4.670333 / 4.666541 / 5.581958 | 0.951166 |
| [Crabbymetrics](fit_crabbymetrics.py) | 0.0329725224647 | 2.7478e-05 | yes | 0.742125 | 0.742125 / 0.738708 / 0.850583 | 0.617000 |
| [Native Rust](main.rs) | 0.0329725224647 | 2.7478e-05 | yes | 0.134458 | 0.137000 / 0.134458 / 0.128208 | 0.821875 |
| [PyEnsmallen](fit_pyensmallen.py) | 0.0329725224647 | 2.7478e-05 | yes | 0.318209 | 0.342750 / 0.318209 / 0.305833 | 0.510917 |
| [Native C++](main.cpp) | 0.0329725224647 | 2.7478e-05 | yes | **0.099292** | 0.107709 / 0.097625 / 0.099292 | 0.376125 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 105
.venv/bin/python tools/run.py aeraej-105
```

The runner checks `private/inputs/aeraej-105.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine cpp` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `477e3d536cb1e727dd629c34999de14c18ade32184e47845f7aca46858bfe96e`
