# Reply: Do Powerful Politicians Really Cause Corporate Downsizing?

Cohen et al. (2017) · [DOI: 10.1086/694203](https://doi.org/10.1086/694203)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#hull-03) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## S03-P001 · PP-REPLY-T1-PA-ALL-CHGEMP

**shock_top1chaironly** (`x0`) · Printed paper or manuscript: **-0.017** · absolute tolerance: **0.0005**.

```text
chgemploy ~ shock_top1chaironly | firm + year
```

166,729 design rows from 166,729 source observations; the reference lists 166,736 observations. Regressor columns: 1. Fixed-effect dimensions: 2.

The archive supplies 166,729 usable firm-years versus 166,736 printed. This checks the coefficient, not the reported sample count.

Source: Main-text Table 1 panel A, including all firms, column 4; state-shock t-statistic row; Hull archive S03-P001

Separate numerical reference: `-0.016550193632684673` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 3.61e-16.
The fastest median fit was Native Rust at 22.3045 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | -0.0165501936327 | 0.00044981 | yes | 131.667791 | 132.512916 / 131.667791 / 130.770666 | 9.230833 |
| [PyFixest](fit_pyfixest.py) | -0.0165501936327 | 0.00044981 | yes | 99.018583 | 99.149833 / 99.018583 / 98.110167 | 10.100166 |
| [Crabbymetrics](fit_crabbymetrics.py) | -0.0165501936327 | 0.00044981 | yes | 1399.200916 | 1399.200916 / 1426.233125 / 1336.753625 | 10.464334 |
| [Native Rust](main.rs) | -0.0165501936327 | 0.00044981 | yes | **22.304458** | 22.549625 / 22.304458 / 22.285958 | 41.563834 |
| [PyEnsmallen](fit_pyensmallen.py) | -0.0165501936327 | 0.00044981 | yes | 133.376333 | 134.727875 / 132.042541 / 133.376333 | 10.821958 |
| [Native C++](main.cpp) | -0.0165501936327 | 0.00044981 | yes | 80.241250 | 80.241250 / 80.135666 / 81.033584 | 23.925791 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[Hull extractor](../../hull/extract.py) · requires the [original archive and prepared tables](../../hull/). See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
../.venv/bin/python hull/extract.py
.venv/bin/python tools/run.py hull-03
```

The runner checks `private/inputs/hull-03.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `ade615c4040a093a46378edbddc6789516b23d9ac07c30f5c06bde3f7d82f36b`
