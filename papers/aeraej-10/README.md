# Religion, Division of Labor, and Conflict: Anti-Semitism in Germany over 600 Years

Sascha O. Becker; Luigi Pascali (2019) · [DOI: 10.1257/aer.20170279](https://doi.org/10.1257/aer.20170279)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-10) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 1, column 1 · t1_c1

**post_protestant_1546** (`x0`) · Indexed table value: **0.052** · absolute tolerance: **0.0005**.

```text
pogrom_small_t ~ post_protestant_1546 + century_14001500 + century_15001600 + century_16001700 | id
```

5,192 design rows from 5,192 source observations. Regressor columns: 4. Fixed-effect dimensions: 1. Unit weights.

Source: DiD Replication Library, aeraej-10, Table 1, column 1 · t1_c1; archived headline value.

Separate numerical reference: `0.0523070198776177` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 1.71e-14.
The fastest median fit was Native C++ at 0.2437 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 0.0523070198776 | 0.00030702 | yes | 0.502333 | 0.540375 / 0.502333 / 0.481041 | 0.808542 |
| [PyFixest](fit_pyfixest.py) | 0.0523070198776 | 0.00030702 | yes | 4.068833 | 4.271250 / 4.000500 / 4.068833 | 0.558791 |
| [Crabbymetrics](fit_crabbymetrics.py) | 0.0523070198776 | 0.00030702 | yes | 1.150750 | 1.161250 / 1.150750 / 1.125709 | 0.594042 |
| [Native Rust](main.rs) | 0.0523070198776 | 0.00030702 | yes | 0.499541 | 0.499541 / 0.509042 / 0.491125 | 1.651416 |
| [PyEnsmallen](fit_pyensmallen.py) | 0.0523070198776 | 0.00030702 | yes | 0.482417 | 0.494167 / 0.482417 / 0.473417 | 0.599500 |
| [Native C++](main.cpp) | 0.0523070198776 | 0.00030702 | yes | **0.243750** | 0.243750 / 0.271834 / 0.241875 | 0.653250 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 10
.venv/bin/python tools/run.py aeraej-10
```

The runner checks `private/inputs/aeraej-10.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine cpp` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `9ff7e22082157096f43b4ab36c4270136d15d17e0d782c721dba7cfd8ceecec4`
