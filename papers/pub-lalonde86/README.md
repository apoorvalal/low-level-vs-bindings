# Evaluating the Econometric Evaluations of Training Programs with Experimental Data

Robert J. LaLonde (1986)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#pub-lalonde86) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 5, unadjusted male experimental comparison

**Assigned to training** (`x0`) · Printed paper or manuscript: **886** · absolute tolerance: **0.5**.

```text
1978 earnings ~ treatment
```

722 design rows from 722 source observations. Regressor columns: 2. Fixed-effect dimensions: 0.

Dehejia’s nsw.dta release of LaLonde’s full male sample: 297 treated, 425 randomized controls. Earnings in 1982 dollars.

Source: LaLonde Table 5, reproduced by Dehejia and Wahba (1999), pp. 1055–56, Table 2A, NSW (1). https://users.nber.org/~rdehejia/papers/dehejia_wahba_jasa.pdf

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 6.82e-11.
The fastest median fit was Native Rust at 0.0050 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 886.303722451 | 0.30372 | yes | 0.187166 | 0.256125 / 0.187166 / 0.170000 | 0.632000 |
| [PyFixest](fit_pyfixest.py) | 886.303722451 | 0.30372 | yes | 2.490042 | 2.766458 / 2.490042 / 2.419375 | 0.882625 |
| [Crabbymetrics](fit_crabbymetrics.py) | 886.303722451 | 0.30372 | yes | 0.158458 | 0.175250 / 0.158458 / 0.151541 | 0.391500 |
| [Native Rust](main.rs) | 886.303722451 | 0.30372 | yes | **0.004959** | 0.007834 / 0.004959 / 0.004083 | 0.227209 |
| [PyEnsmallen](fit_pyensmallen.py) | 886.303722451 | 0.30372 | yes | 0.179458 | 0.210000 / 0.179458 / 0.173333 | 0.493125 |
| [Native C++](main.cpp) | 886.303722451 | 0.30372 | yes | 0.011625 | 0.014416 / 0.011625 / 0.011292 | 0.108333 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[Public downloads](../../publicstudies/prepare.py) · Python, pandas, NumPy and curl. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
.venv/bin/python publicstudies/prepare.py
.venv/bin/python tools/run.py pub-lalonde86
```

The runner checks `private/inputs/pub-lalonde86.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `f0d08acaa3886774fb5b5657bd408bd62bc1ef9c8ca5f8ab37599867e520b83a`
