# The Local Political Economy Effects of School Construction in Indonesia

Monica Martinez-Bravo (2017) · [DOI: 10.1257/app.20150447](https://doi.org/10.1257/app.20150447)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-390) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 6 · t6_c1

**post92** (`x0`) · Indexed table value: **0.433** · absolute tolerance: **0.0005**.

```text
yrsedu ~ post92 + i(year, ref = 1986) | v_id
```

59,130 design rows from 59,130 source observations. Regressor columns: 6. Fixed-effect dimensions: 1. Unit weights.

Source: DiD Replication Library, aeraej-390, Table 6 · t6_c1; archived headline value.

Separate numerical reference: `0.432970037469049` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 8.78e-13.
The fastest median fit was Native C++ at 5.1026 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 0.432970037501 | 2.9962e-05 | yes | 5.869792 | 5.880042 / 5.869792 / 5.841708 | 3.856000 |
| [PyFixest](fit_pyfixest.py) | 0.432970037502 | 2.9962e-05 | yes | 14.549292 | 14.226917 / 14.954709 / 14.549292 | 4.485166 |
| [Crabbymetrics](fit_crabbymetrics.py) | 0.432970037501 | 2.9962e-05 | yes | 22.046041 | 21.907750 / 22.046041 / 23.821084 | 4.420458 |
| [Native Rust](main.rs) | 0.432970037501 | 2.9962e-05 | yes | 7.244625 | 7.250083 / 7.244625 / 7.228083 | 17.661958 |
| [PyEnsmallen](fit_pyensmallen.py) | 0.432970037502 | 2.9962e-05 | yes | 6.573667 | 6.660750 / 6.573667 / 6.554583 | 3.862542 |
| [Native C++](main.cpp) | 0.432970037501 | 2.9962e-05 | yes | **5.102583** | 5.123334 / 5.089583 / 5.102583 | 10.115583 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 390
.venv/bin/python tools/run.py aeraej-390
```

The runner checks `private/inputs/aeraej-390.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine cpp` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `9da52efd78fe65fdadf05f502c0993fd9cc67fa88425fdb1f4db6eeee5f81668`
