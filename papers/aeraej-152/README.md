# The Economics of Speed: The Electrification of the Streetcar System and the Decline of Mom-and-Pop Stores in Boston, 1885-1905

Wei You (2021) · [DOI: 10.1257/app.20180795](https://doi.org/10.1257/app.20180795)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-152) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 3 · t3_c1

**treat25_after** (`x0`) · Indexed table value: **-0.18** · absolute tolerance: **0.005**.

```text
Sole ~ treat25 + treat75 + after + treat25_after + treat75_after + treatCBD_after | grid
```

330 design rows from 330 source observations. Regressor columns: 6. Fixed-effect dimensions: 1. Uses nonuniform weights.

Source: DiD Replication Library, aeraej-152, Table 3 · t3_c1; archived headline value.

Separate numerical reference: `-0.179503477588299` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 6.94e-16.
The fastest median fit was Native C++ at 0.0262 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | -0.179503477588 | 0.00049652 | yes | 0.247709 | 0.251000 / 0.247709 / 0.245958 | 0.404417 |
| [PyFixest](fit_pyfixest.py) | -0.179503477588 | 0.00049652 | yes | 3.594875 | 3.594875 / 3.507291 / 3.625500 | 0.425959 |
| [Crabbymetrics](fit_crabbymetrics.py) | -0.179503477588 | 0.00049652 | yes | 0.788250 | 0.788250 / 0.878375 / 0.746209 | 0.596708 |
| [Native Rust](main.rs) | -0.179503477588 | 0.00049652 | yes | 0.043084 | 0.046500 / 0.043084 / 0.042666 | 0.177667 |
| [PyEnsmallen](fit_pyensmallen.py) | -0.179503477588 | 0.00049652 | yes | 0.217958 | 0.242834 / 0.217958 / 0.203042 | 0.636833 |
| [Native C++](main.cpp) | -0.179503477588 | 0.00049652 | yes | **0.026209** | 0.029416 / 0.025583 / 0.026209 | 0.091875 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 152
.venv/bin/python tools/run.py aeraej-152
```

The runner checks `private/inputs/aeraej-152.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine cpp` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `0e6f96461f28cc3cfcf19a50c5307abc58f2c0233e3e12dcc4722c7cc408bf21`
