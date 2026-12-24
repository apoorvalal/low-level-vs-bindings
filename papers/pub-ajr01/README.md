# The Colonial Origins of Comparative Development: An Empirical Investigation

Daron Acemoglu; Simon Johnson; James A. Robinson (2001) · [DOI: 10.1257/aer.91.5.1369](https://doi.org/10.1257/aer.91.5.1369)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#pub-ajr01) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 2, column (2), base sample

**Protection against expropriation** (`x0`) · Printed paper or manuscript: **0.52** · absolute tolerance: **0.005**.

```text
log GDP per capita 1995 ~ average protection 1985–1995
```

64 design rows from 64 source observations. Regressor columns: 2. Fixed-effect dimensions: 0.

QuantEcon copy of maketable2.dta, baseco = 1. This is the descriptive OLS slope.

Source: AER, Table 2(2). https://economics.mit.edu/sites/default/files/publications/colonial-origins-of-comparative-development.pdf

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 6.77e-15.
The fastest median fit was Native Rust at 0.0011 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 0.522107029725 | 0.002107 | yes | 0.146542 | 0.172833 / 0.146542 / 0.144458 | 0.441875 |
| [PyFixest](fit_pyfixest.py) | 0.522107029725 | 0.002107 | yes | 2.375708 | 2.663708 / 2.375708 / 2.289250 | 0.657958 |
| [Crabbymetrics](fit_crabbymetrics.py) | 0.522107029725 | 0.002107 | yes | 0.109083 | 0.135958 / 0.109083 / 0.104834 | 0.355167 |
| [Native Rust](main.rs) | 0.522107029725 | 0.002107 | yes | **0.001083** | 0.001083 / 0.001500 / 0.000834 | 0.061417 |
| [PyEnsmallen](fit_pyensmallen.py) | 0.522107029725 | 0.002107 | yes | 0.134792 | 0.172916 / 0.134792 / 0.125417 | 0.575917 |
| [Native C++](main.cpp) | 0.522107029725 | 0.002107 | yes | 0.002417 | 0.003625 / 0.002417 / 0.002250 | 0.039709 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[Public downloads](../../publicstudies/prepare.py) · Python, pandas, NumPy and curl. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
.venv/bin/python publicstudies/prepare.py
.venv/bin/python tools/run.py pub-ajr01
```

The runner checks `private/inputs/pub-ajr01.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `f8c91a2fabe64cbde1e449a2ed7a3585226a891c55207a887f9f5af551246f9c`
