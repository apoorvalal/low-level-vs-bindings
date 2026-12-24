# Trickle-Down Ethnic Politics: Drunk and Absent in the Kenya Police Force (1957-1970)

Oliver Vanden Eynde; Patrick M. Kuhn; Alexander Moradi (2018) · [DOI: 10.1257/pol.20160384](https://doi.org/10.1257/pol.20160384)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-78) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 2 · t2_c3

**kanu_power** (`x0`) · Indexed table value: **0.028** · absolute tolerance: **0.0005**.

```text
offense_dum ~ kanu_power + weight | uniqid + year
```

44,689 design rows from 44,689 source observations. Regressor columns: 2. Fixed-effect dimensions: 2. Unit weights.

Source: DiD Replication Library, aeraej-78, Table 2 · t2_c3; archived headline value.

Separate numerical reference: `0.02814122355643` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 1.24e-15.
The fastest median fit was Native Rust at 6.9686 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 0.0281412235564 | 0.00014122 | yes | 33.497375 | 33.418000 / 33.497375 / 33.503042 | 2.815167 |
| [PyFixest](fit_pyfixest.py) | 0.0281412235564 | 0.00014122 | yes | 26.563458 | 25.741542 / 26.563458 / 26.585833 | 2.817750 |
| [Crabbymetrics](fit_crabbymetrics.py) | 0.0281412235564 | 0.00014122 | yes | 156.029958 | 150.665500 / 157.505375 / 156.029958 | 2.683208 |
| [Native Rust](main.rs) | 0.0281412235564 | 0.00014122 | yes | **6.968625** | 6.968625 / 6.974792 / 6.892875 | 11.410333 |
| [PyEnsmallen](fit_pyensmallen.py) | 0.0281412235564 | 0.00014122 | yes | 33.317625 | 33.289084 / 33.331416 / 33.317625 | 2.534167 |
| [Native C++](main.cpp) | 0.0281412235564 | 0.00014122 | yes | 19.206458 | 19.683041 / 19.176625 / 19.206458 | 5.319959 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 78
.venv/bin/python tools/run.py aeraej-78
```

The runner checks `private/inputs/aeraej-78.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `221b50421ff7156f1c3142f3ae1fbddce3a51eec9e983061ed161180ba117702`
