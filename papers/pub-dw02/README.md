# Propensity Score-Matching Methods for Nonexperimental Causal Studies

Rajeev H. Dehejia; Sadek Wahba (2002) · [DOI: 10.1162/003465302317331982](https://doi.org/10.1162/003465302317331982)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#pub-dw02) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 2, NSW row, experimental difference in means

**Assigned to training** (`x0`) · Printed paper or manuscript: **1794** · absolute tolerance: **0.5**.

```text
1978 earnings ~ treatment
```

445 design rows from 445 source observations. Regressor columns: 2. Fixed-effect dimensions: 0.

causaldata::nsw_mixtape, 185 treated and 260 randomized controls with 1974 earnings available. Experimental benchmark only; this is a subset of LaLonde’s male sample.

Source: Review of Economics and Statistics, Table 2 and note 8. https://users.nber.org/~rdehejia/papers/matching.pdf

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 7.3e-11.
The fastest median fit was Native Rust at 0.0037 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 1794.34238185 | 0.34238 | yes | 0.172166 | 0.206917 / 0.170708 / 0.172166 | 0.343375 |
| [PyFixest](fit_pyfixest.py) | 1794.34238185 | 0.34238 | yes | 2.442000 | 2.704666 / 2.442000 / 2.364167 | 0.329208 |
| [Crabbymetrics](fit_crabbymetrics.py) | 1794.34238185 | 0.34238 | yes | 0.151166 | 0.179875 / 0.151166 / 0.142333 | 0.370791 |
| [Native Rust](main.rs) | 1794.34238185 | 0.34238 | yes | **0.003709** | 0.006542 / 0.003709 / 0.002708 | 0.178584 |
| [PyEnsmallen](fit_pyensmallen.py) | 1794.34238185 | 0.34238 | yes | 0.183583 | 0.240375 / 0.183583 / 0.162375 | 0.619666 |
| [Native C++](main.cpp) | 1794.34238185 | 0.34238 | yes | 0.008166 | 0.012250 / 0.008166 / 0.007791 | 0.074125 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[Public downloads](../../publicstudies/prepare.py) · Python, pandas, NumPy and curl. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
.venv/bin/python publicstudies/prepare.py
.venv/bin/python tools/run.py pub-dw02
```

The runner checks `private/inputs/pub-dw02.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `3260e25cfe9f7c87a541a2a1a58ea1024d75d3c9f5f37732b78562aaf96f7f19`
