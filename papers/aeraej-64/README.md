# Family Formation and Crime

Maxim Massenkoff; Evan K. Rose (2024) · [DOI: 10.1257/app.20220751](https://doi.org/10.1257/app.20220751)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-64) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 3a · t3a_c3

**liveXafter_birth** (`x0`) · Indexed table value: **0.01806** · absolute tolerance: **5e-06**.

```text
binary_four_main ~ fa_over18 + fa_over21 + p_age1 + p_age2 + p_age3 + p_age4 + p_age5 + preg_dums1 + preg_dums2 + after_birth + liveXafter_birth | event_id
```

66,479 design rows from 66,479 source observations. Regressor columns: 9. Fixed-effect dimensions: 1. Unit weights.

Source: DiD Replication Library, aeraej-64, Table 3a · t3a_c3; archived headline value.

Separate numerical reference: `0.0180647565561375` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 3.49e-12.
The fastest median fit was Native C++ at 7.7410 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 0.0180647562368 | 4.7562e-06 | yes | 9.137250 | 9.624250 / 9.121333 / 9.137250 | 8.591042 |
| [PyFixest](fit_pyfixest.py) | 0.0180647562403 | 4.7562e-06 | yes | 18.982625 | 18.500917 / 18.982625 / 20.587000 | 8.891750 |
| [Crabbymetrics](fit_crabbymetrics.py) | 0.0180647562368 | 4.7562e-06 | yes | 70.132125 | 70.132125 / 66.265291 / 72.678209 | 9.567959 |
| [Native Rust](main.rs) | 0.0180647562368 | 4.7562e-06 | yes | 11.523292 | 11.645292 / 11.523292 / 11.473958 | 26.525667 |
| [PyEnsmallen](fit_pyensmallen.py) | 0.0180647562368 | 4.7562e-06 | yes | 8.102000 | 8.035167 / 8.102000 / 8.428792 | 8.677208 |
| [Native C++](main.cpp) | 0.0180647562368 | 4.7562e-06 | yes | **7.740958** | 7.785208 / 7.696750 / 7.740958 | 20.901042 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 64
.venv/bin/python tools/run.py aeraej-64
```

The runner checks `private/inputs/aeraej-64.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine cpp` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `2e0d1339690c3c7e85847dc878d6d2464ab8ce2b151fee484410eb937c290955`
