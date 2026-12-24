# Tax Me, but Spend Wisely? Sources of Public Finance and Government Accountability

Lucie Gadenne (2016) · [DOI: 10.1257/app.20150509](https://doi.org/10.1257/app.20150509)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-161) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 3 · t3_c2

**pmat** (`x0`) · High-precision archive value: **11.6119335237** · absolute tolerance: **1.1611934e-05**.

```text
tax_pc_r ~ pmat + applied + gdp_pc_r + pop + serv_gdp + agr_gdp + herf + second_term + yr1 + yr2 + yr3 + yr4 + yr5 + yr6 + yr7 + yr8 + yr9 + yr10 + yr11 + yr12 + yr13 + yr14 + pol1 + pol2 + pol3 + pol4 + pol5 + pol6 + pol7 + pol8 + pol9 + pol10 + pol11 + pol12 + pol13 + pol14 + pol15 + pol16 + pol17 + pol18 + pol19 + pol20 + pol21 + pol22 + pol23 + pol24 + pol25 + pol26 + pol27 + pol28 + pol29 + pol30 + pol31 + pol32 | id_c
```

57,507 design rows from 57,507 source observations. Regressor columns: 51. Fixed-effect dimensions: 1. Unit weights.

A circulating 2016 draft has a different estimate (11.630) and standard error. This comparison uses the archived specification and numeric target.

Source: DiD Replication Library, aeraej-161, Table 3 · t3_c2; archived headline value.

Separate numerical reference: `11.6119335236861` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 4.78e-12.
The fastest median fit was PyEnsmallen at 51.0606 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 11.6119335237 | 1.4527e-11 | yes | 64.356458 | 65.252208 / 64.356458 / 63.927250 | 17.111959 |
| [PyFixest](fit_pyfixest.py) | 11.6119335237 | 9.8854e-12 | yes | 56.136583 | 54.804875 / 59.123041 / 56.136583 | 16.145583 |
| [Crabbymetrics](fit_crabbymetrics.py) | 11.6119335237 | 1.4596e-11 | yes | 655.864083 | 655.864083 / 661.286209 / 640.390750 | 15.885291 |
| [Native Rust](main.rs) | 11.6119335237 | 1.457e-11 | yes | 76.785750 | 76.785750 / 76.602666 / 77.891833 | 63.506000 |
| [PyEnsmallen](fit_pyensmallen.py) | 11.6119335237 | 1.3813e-11 | yes | **51.060625** | 51.156084 / 51.060625 / 50.807667 | 16.375458 |
| [Native C++](main.cpp) | 11.6119335237 | 1.4666e-11 | yes | 76.236334 | 76.236334 / 76.096584 / 76.648500 | 64.367584 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 161
.venv/bin/python tools/run.py aeraej-161
```

The runner checks `private/inputs/aeraej-161.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine pyensmallen` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `8569508f9df7bc0c459046fc0ff4dd11c38c70c7f9e9b9dc18d1d0d205f702a2`
