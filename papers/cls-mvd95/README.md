# Workers’ Compensation and Injury Duration: Evidence from a Natural Experiment

Bruce D. Meyer; W. Kip Viscusi; David Durbin (1995)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#cls-mvd95) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 4, column (7), Kentucky, mean of log duration

**High earnings × post** (`x0`) · Printed paper or manuscript: **0.19** · absolute tolerance: **0.005**.

```text
ldurat ~ afhigh | highearn + afchnge
```

5,626 design rows from 5,626 source observations. Regressor columns: 1. Fixed-effect dimensions: 2.

wooldridge::injury, Kentucky only. The interaction recovers the unadjusted two-by-two difference in differences.

Source: American Economic Review 85, p. 331, Table 4. https://voices.uchicago.edu/brucemeyer/files/2019/11/MeyerViscusiDurbinAER1995.pdf

Separate numerical reference: `0.190601200658685` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 3.33e-15.
The fastest median fit was Native Rust at 0.3872 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 0.190601200659 | 0.0006012 | yes | 0.838917 | 0.870916 / 0.838917 / 0.834208 | 0.572791 |
| [PyFixest](fit_pyfixest.py) | 0.190601200659 | 0.0006012 | yes | 4.471209 | 4.748167 / 4.471209 / 4.313125 | 0.605542 |
| [Crabbymetrics](fit_crabbymetrics.py) | 0.190601200659 | 0.0006012 | yes | 1.226791 | 1.291208 / 1.226791 / 1.195625 | 0.847958 |
| [Native Rust](main.rs) | 0.190601200659 | 0.0006012 | yes | **0.387209** | 0.400000 / 0.294917 / 0.387209 | 1.612458 |
| [PyEnsmallen](fit_pyensmallen.py) | 0.190601200659 | 0.0006012 | yes | 0.841541 | 0.862500 / 0.839792 / 0.841541 | 0.663458 |
| [Native C++](main.cpp) | 0.190601200659 | 0.0006012 | yes | 0.462708 | 0.470000 / 0.462708 / 0.458458 | 0.699041 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[Public datasets](../../classics/prepare.R) · [R dependencies](../../classics/). See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
(cd classics && Rscript prepare.R)
.venv/bin/python tools/run.py cls-mvd95
```

The runner checks `private/inputs/cls-mvd95.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `0e0ab1095585715eb2f7582663bff782b99e2a52c2faea65c85fe70ed3497b0f`
