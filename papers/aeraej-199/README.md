# Buffalo Hunt: International Trade and the Virtual Extinction of the North American Bison

M. Scott Taylor (2011) · [DOI: 10.1257/aer.101.7.3162](https://doi.org/10.1257/aer.101.7.3162)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-199) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 2 · t2_c6

**streat** (`x0`) · Indexed table value: **4.378** · absolute tolerance: **0.0005**.

```text
share ~ 0 + europe + can + time + streat
```

66 design rows from 66 source observations. Regressor columns: 4. Fixed-effect dimensions: 0. Unit weights.

Source: DiD Replication Library, aeraej-199, Table 2 · t2_c6; archived headline value.

Separate numerical reference: `4.37809414392334` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 2.49e-14.
The fastest median fit was Native Rust at 0.0016 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 4.37809414392 | 9.4144e-05 | yes | 0.148209 | 0.158459 / 0.142667 / 0.148209 | 0.388709 |
| [PyFixest](fit_pyfixest.py) | 4.37809414392 | 9.4144e-05 | yes | 2.383541 | 2.508833 / 2.383541 / 2.360083 | 0.372750 |
| [Crabbymetrics](fit_crabbymetrics.py) | 4.37809414392 | 9.4144e-05 | yes | 0.145000 | 0.170334 / 0.145000 / 0.129166 | 0.396917 |
| [Native Rust](main.rs) | 4.37809414392 | 9.4144e-05 | yes | **0.001625** | 0.002708 / 0.001625 / 0.001500 | 0.073125 |
| [PyEnsmallen](fit_pyensmallen.py) | 4.37809414392 | 9.4144e-05 | yes | 0.146334 | 0.169166 / 0.146334 / 0.133000 | 0.603125 |
| [Native C++](main.cpp) | 4.37809414392 | 9.4144e-05 | yes | 0.003459 | 0.006750 / 0.003459 / 0.002958 | 0.037625 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 199
.venv/bin/python tools/run.py aeraej-199
```

The runner checks `private/inputs/aeraej-199.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `4ec5496b34aa78ca07033452a512a1631369a485c4829a2ceda2da28804300eb`
