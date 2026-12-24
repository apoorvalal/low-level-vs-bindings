# One Mandarin Benefits the Whole Clan: Hometown Favoritism in an Authoritarian Regime

Quoc-Anh Do; Kieu-Trang Nguyen; Anh N. Tran (2017) · [DOI: 10.1257/app.20130472](https://doi.org/10.1257/app.20130472)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-392) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 2 · t2_c1

**PowerCapital** (`x0`) · Indexed table value: **0.227** · absolute tolerance: **0.0005**.

```text
Infras3yr ~ PowerCapital + logComAvgInc + logComPop + i(ComZone) + i(Year) | ComID
```

1,237 design rows from 1,237 source observations. Regressor columns: 10. Fixed-effect dimensions: 1. Unit weights.

Source: DiD Replication Library, aeraej-392, Table 2 · t2_c1; archived headline value.

Separate numerical reference: `0.226655591910149` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 4.8e-15.
The fastest median fit was Native C++ at 0.1325 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 0.22665559191 | 0.00034441 | yes | 0.413542 | 0.437708 / 0.413542 / 0.389125 | 0.508959 |
| [PyFixest](fit_pyfixest.py) | 0.22665559191 | 0.00034441 | yes | 4.309500 | 4.454042 / 4.309500 / 4.182292 | 0.744791 |
| [Crabbymetrics](fit_crabbymetrics.py) | 0.22665559191 | 0.00034441 | yes | 0.799916 | 0.845500 / 0.799916 / 0.772459 | 0.550333 |
| [Native Rust](main.rs) | 0.22665559191 | 0.00034441 | yes | 0.283541 | 0.290500 / 0.281458 / 0.283541 | 0.555875 |
| [PyEnsmallen](fit_pyensmallen.py) | 0.22665559191 | 0.00034441 | yes | 0.377459 | 0.408833 / 0.377459 / 0.360583 | 0.813667 |
| [Native C++](main.cpp) | 0.22665559191 | 0.00034441 | yes | **0.132459** | 0.133083 / 0.125917 / 0.132459 | 0.405250 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 392
.venv/bin/python tools/run.py aeraej-392
```

The runner checks `private/inputs/aeraej-392.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine cpp` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `be2d07f8ac6a60b4034b698c130e7fdfe4d8b4779766ce99477edb85ff0529a8`
