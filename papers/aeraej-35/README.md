# Environmental Regulations, Air and Water Pollution, and Infant Mortality in India

Michael Greenstone; Rema Hanna (2014) · [DOI: 10.1257/aer.104.10.3038](https://doi.org/10.1257/aer.104.10.3038)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-35) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 3 · t3_c1_cat_spm

**catconvpolicy** (`x0`) · Indexed table value: **8.01** · absolute tolerance: **0.005**.

```text
e_spm_mean ~ scaprange + scappolicy + tauSCL + tauSCR + catrange + catconvpolicy + tauCATL + tauCATR + lit_urban + mean | city + year
```

1,172 design rows from 1,172 source observations. Regressor columns: 8. Fixed-effect dimensions: 2. Uses nonuniform weights.

Source: DiD Replication Library, aeraej-35, Table 3 · t3_c1_cat_spm; archived headline value.

Separate numerical reference: `8.01476783965014` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 5.33e-14.
The fastest median fit was Native Rust at 0.4415 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 8.01476783965 | 0.0047678 | yes | 1.736583 | 1.778875 / 1.736583 / 1.673583 | 0.767917 |
| [PyFixest](fit_pyfixest.py) | 8.01476783965 | 0.0047678 | yes | 4.633250 | 4.757375 / 4.532666 / 4.633250 | 0.524208 |
| [Crabbymetrics](fit_crabbymetrics.py) | 8.01476783965 | 0.0047678 | yes | 10.418083 | 10.418083 / 10.171833 / 10.779833 | 0.571042 |
| [Native Rust](main.rs) | 8.01476783965 | 0.0047678 | yes | **0.441458** | 0.464000 / 0.435666 / 0.441458 | 0.596250 |
| [PyEnsmallen](fit_pyensmallen.py) | 8.01476783965 | 0.0047678 | yes | 1.574042 | 1.571416 / 1.574042 / 1.592000 | 0.520459 |
| [Native C++](main.cpp) | 8.01476783965 | 0.0047678 | yes | 0.500542 | 0.500542 / 0.498959 / 0.503584 | 0.456542 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 35
.venv/bin/python tools/run.py aeraej-35
```

The runner checks `private/inputs/aeraej-35.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `ebeab387db52d7b24073d821ff820fd997aaf3a74478e45e14c410fa48031eba`
