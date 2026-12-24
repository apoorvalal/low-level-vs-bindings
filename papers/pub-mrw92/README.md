# A Contribution to the Empirics of Economic Growth

N. Gregory Mankiw; David Romer; David N. Weil (1992) · [DOI: 10.2307/2118477](https://doi.org/10.2307/2118477)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#pub-mrw92) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table I, unrestricted non-oil sample

**log(I/GDP)** (`x0`) · Printed paper or manuscript: **1.42** · absolute tolerance: **0.005**.

```text
log(GDP85) ~ log(invest/100) + log(popgrowth/100 + 0.05)
```

98 design rows from 98 source observations. Regressor columns: 3. Fixed-effect dimensions: 0.

AER::GrowthDJ. GDP per working-age person; investment and population growth converted from percent.

Source: QJE, Table I, first column. https://eml.berkeley.edu/~dromer/papers/MRW_QJE1992.pdf

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 3.46e-14.
The fastest median fit was Native Rust at 0.0014 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 1.42401428337 | 0.0040143 | yes | 0.168167 | 0.196542 / 0.168167 / 0.151375 | 0.543292 |
| [PyFixest](fit_pyfixest.py) | 1.42401428337 | 0.0040143 | yes | 2.523833 | 2.783292 / 2.523833 / 2.451292 | 0.343709 |
| [Crabbymetrics](fit_crabbymetrics.py) | 1.42401428337 | 0.0040143 | yes | 0.121417 | 0.143666 / 0.121417 / 0.118334 | 0.449083 |
| [Native Rust](main.rs) | 1.42401428337 | 0.0040143 | yes | **0.001375** | 0.009416 / 0.001375 / 0.001291 | 0.077542 |
| [PyEnsmallen](fit_pyensmallen.py) | 1.42401428337 | 0.0040143 | yes | 0.167625 | 0.217959 / 0.167625 / 0.144167 | 0.596875 |
| [Native C++](main.cpp) | 1.42401428337 | 0.0040143 | yes | 0.003708 | 0.006791 / 0.003708 / 0.003500 | 0.052584 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[Public downloads](../../publicstudies/prepare.py) · Python, pandas, NumPy and curl. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
.venv/bin/python publicstudies/prepare.py
.venv/bin/python tools/run.py pub-mrw92
```

The runner checks `private/inputs/pub-mrw92.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `95ca3dc01e455623aeb7d5562657f3150a7b7ee89d39da8c35fbde4677ffb380`
