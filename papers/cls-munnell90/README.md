# How Does Public Infrastructure Affect Regional Economic Performance?

Alicia H. Munnell (1990)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#cls-munnell90) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 5, equation (3), public capital

**log public capital** (`x0`) · Printed paper or manuscript: **.15** · absolute tolerance: **0.005**.

```text
log(gsp) ~ log(pcap) + log(pc) + log(emp) + unemp
```

816 design rows from 816 source observations. Regressor columns: 5. Fixed-effect dimensions: 0.

plm::Produc, 48 states over 1970–86. Pooled unrestricted regression. The archive estimate narrowly exceeds the rounding interval for the printed coefficient.

Source: Federal Reserve Bank of Boston, Conference Series 34, p. 77, Table 5. https://www.bostonfed.org/economic/conf/conf34/conf34c.pdf

Separate numerical reference: `0.155007005166591` (see `source_error` in the CSV).

## Coefficients and runtimes

0/6 estimates fall within tolerance. The range across methods is 4.62e-13.
The fastest median fit was Native Rust at 0.0129 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 0.155007005167 | 0.005007 | no | 0.235041 | 0.320833 / 0.235041 / 0.231292 | 0.454375 |
| [PyFixest](fit_pyfixest.py) | 0.155007005167 | 0.005007 | no | 2.805875 | 3.097542 / 2.805875 / 2.756625 | 0.442166 |
| [Crabbymetrics](fit_crabbymetrics.py) | 0.155007005167 | 0.005007 | no | 0.211875 | 0.250416 / 0.211875 / 0.210625 | 0.798750 |
| [Native Rust](main.rs) | 0.155007005167 | 0.005007 | no | **0.012875** | 0.030333 / 0.012875 / 0.011958 | 0.333500 |
| [PyEnsmallen](fit_pyensmallen.py) | 0.155007005167 | 0.005007 | no | 0.248666 | 0.282584 / 0.248666 / 0.228958 | 0.685459 |
| [Native C++](main.cpp) | 0.155007005167 | 0.005007 | no | 0.032708 | 0.037625 / 0.032708 / 0.032291 | 0.260583 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[Public datasets](../../classics/prepare.R) · [R dependencies](../../classics/). See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
(cd classics && Rscript prepare.R)
.venv/bin/python tools/run.py cls-munnell90
```

The runner checks `private/inputs/cls-munnell90.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `c83fa405fb89c17048d88a75fbd2b5f12723d8e8d987be9161e17926ea88ffc0`
