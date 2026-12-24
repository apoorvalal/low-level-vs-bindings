# The Costs of Patronage: Evidence from the British Empire

Guo Xu (2018) · [DOI: 10.1257/aer.20171339](https://doi.org/10.1257/aer.20171339)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-158) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 4 · t4_c2_post1930_connected

**post1930_connected** (`x0`) · Indexed table value: **-0.123** · absolute tolerance: **0.0005**.

```text
log_salary_governor_gbp ~ no_colonies + connected + post1930_connected | aid + year + duration
```

3,510 design rows from 3,510 source observations. Regressor columns: 3. Fixed-effect dimensions: 3. Unit weights.

Source: DiD Replication Library, aeraej-158, Table 4 · t4_c2_post1930_connected; archived headline value.

Separate numerical reference: `-0.123078697063942` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 1.54e-15.
The fastest median fit was Native Rust at 1.8540 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | -0.123078696978 | 7.8697e-05 | yes | 310.210500 | 317.737834 / 308.603000 / 310.210500 | 0.620125 |
| [PyFixest](fit_pyfixest.py) | -0.123078696978 | 7.8697e-05 | yes | 129.118708 | 128.989625 / 129.118708 / 135.849333 | 0.846541 |
| [Crabbymetrics](fit_crabbymetrics.py) | -0.123078696978 | 7.8697e-05 | yes | 17.018542 | 17.031750 / 17.018542 / 16.946833 | 0.882667 |
| [Native Rust](main.rs) | -0.123078696978 | 7.8697e-05 | yes | **1.854000** | 1.854166 / 1.752792 / 1.854000 | 1.140458 |
| [PyEnsmallen](fit_pyensmallen.py) | -0.123078696978 | 7.8697e-05 | yes | 312.046958 | 312.046958 / 315.743042 / 310.005583 | 0.598166 |
| [Native C++](main.cpp) | -0.123078696978 | 7.8697e-05 | yes | 134.894333 | 134.556375 / 134.894333 / 136.638541 | 0.646333 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 158
.venv/bin/python tools/run.py aeraej-158
```

The runner checks `private/inputs/aeraej-158.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `0c232f7f88612eabebd42310a7cec1fb1769a2de3a8ac75ddaa31c8bb916e80d`
