# Do Consumers Exploit Commitment Opportunities? Evidence from Natural Experiments Involving Liquor Consumption

B. Douglas Bernheim; Jonathan Meer; Neva K. Novarro (2016) · [DOI: 10.1257/pol.20130351](https://doi.org/10.1257/pol.20130351)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-403) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 3 · t3_c1

**liqonsun** (`x0`) · Indexed table value: **0.0094** · absolute tolerance: **5e-05**.

```text
logliq ~ liqonsun + liqoffsun + liquortax + cigtax + unempw + popover18 + liqage18 + liqage19 + liqage20 + liqonOBH + liqoffOBH + liqonOBO + liqoffOBO + allow + restr | id + year
```

1,196 design rows from 1,196 source observations. Regressor columns: 15. Fixed-effect dimensions: 2. Unit weights.

Source: DiD Replication Library, aeraej-403, Table 3 · t3_c1; archived headline value.

Separate numerical reference: `0.0094119885341405` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 2.43e-17.
The fastest median fit was Native Rust at 0.6030 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 0.00941198853414 | 1.1989e-05 | yes | 2.252750 | 2.290375 / 2.252750 / 2.224875 | 0.936916 |
| [PyFixest](fit_pyfixest.py) | 0.00941198853414 | 1.1989e-05 | yes | 6.122209 | 6.286250 / 5.942667 / 6.122209 | 0.737375 |
| [Crabbymetrics](fit_crabbymetrics.py) | 0.00941198853414 | 1.1989e-05 | yes | 2.571792 | 2.571792 / 2.575833 / 2.535083 | 0.711500 |
| [Native Rust](main.rs) | 0.00941198853414 | 1.1989e-05 | yes | **0.603042** | 0.603042 / 0.602500 / 0.606417 | 0.870459 |
| [PyEnsmallen](fit_pyensmallen.py) | 0.00941198853414 | 1.1989e-05 | yes | 2.223875 | 2.191875 / 2.223875 / 2.225792 | 0.746500 |
| [Native C++](main.cpp) | 0.00941198853414 | 1.1989e-05 | yes | 0.957208 | 0.957208 / 0.950333 / 0.957500 | 0.810583 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 403
.venv/bin/python tools/run.py aeraej-403
```

The runner checks `private/inputs/aeraej-403.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `0c407456bfff8be499ea2b1ff16ecfa4d99ed82aff0a9d37f3741bf1f5709303`
