# Bargaining in the Shadow of the Law: Divorce Laws and Family Distress

Betsey Stevenson; Justin Wolfers (2006) · [DOI: 10.1093/qje/121.1.267](https://doi.org/10.1093/qje/121.1.267)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#cls-sw06) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table I, column (1f), year of change

**Reform year (percent)** (`x0`) · Printed paper or manuscript: **1.6** · absolute tolerance: **0.05**.

```text
100 × suicrt ~ factor(event) | st + year
```

1,683 design rows from 1,683 source observations. Regressor columns: 11. Fixed-effect dimensions: 2.

bacondecomp::divorce, women, 1964–96. The suicide rate is scaled by its unweighted mean and multiplied by 100. Include reform year, two-year exposure bins and a 19+ bin; omit pre-reform periods.

Source: Quarterly Journal of Economics 121, Table I, first row. https://users.nber.org/~jwolfers/papers/bargaining_in_the_shadow_of_the_law.pdf

Separate numerical reference: `1.5940144455818` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 4.53e-14.
The fastest median fit was Native C++ at 0.3017 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 1.59401444558 | 0.0059856 | yes | 0.798042 | 0.845750 / 0.798042 / 0.788167 | 1.067542 |
| [PyFixest](fit_pyfixest.py) | 1.59401444558 | 0.0059856 | yes | 5.162125 | 5.395625 / 5.162125 / 4.989875 | 0.715166 |
| [Crabbymetrics](fit_crabbymetrics.py) | 1.59401444558 | 0.0059856 | yes | 1.512667 | 1.602459 / 1.512667 / 1.496875 | 0.530875 |
| [Native Rust](main.rs) | 1.59401444558 | 0.0059856 | yes | 0.357958 | 0.364209 / 0.357584 / 0.357958 | 0.830291 |
| [PyEnsmallen](fit_pyensmallen.py) | 1.59401444558 | 0.0059856 | yes | 0.710250 | 0.729916 / 0.710250 / 0.707709 | 0.574709 |
| [Native C++](main.cpp) | 1.59401444558 | 0.0059856 | yes | **0.301709** | 0.301709 / 0.300417 / 0.309458 | 0.547959 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[Public datasets](../../classics/prepare.R) · [R dependencies](../../classics/). See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
(cd classics && Rscript prepare.R)
.venv/bin/python tools/run.py cls-sw06
```

The runner checks `private/inputs/cls-sw06.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine cpp` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `82a4da5297eb9fae290412861fec9b4fa30d2ab8aab61b1be16968a86870d423`
