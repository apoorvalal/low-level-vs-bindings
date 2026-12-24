# Upstream and Downstream Impacts of College Merit-Based Financial Aid for Low-Income Students: Ser Pilo Paga in Colombia

Juliana Londono-Velez; Catherine Rodriguez; Fabio Sanchez (2020) · [DOI: 10.1257/pol.20180131](https://doi.org/10.1257/pol.20180131)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-12) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Appendix Table A6, Row 1, Column 1 · ta6_r1_c1_did

**did** (`x0`) · Indexed table value: **0.0384** · absolute tolerance: **5e-05**.

```text
ai123 ~ post + ss + did | icfes_municipality
```

2,816,514 design rows from 2,816,514 source observations; the reference lists 2,816,513 observations. Regressor columns: 3. Fixed-effect dimensions: 1. Unit weights.

The indexed sample is 2,816,513 versus 2,816,514 fitted rows. This is a coefficient comparison only.

Source: DiD Replication Library, aeraej-12, Appendix Table A6, Row 1, Column 1 · ta6_r1_c1_did; archived headline value.

Separate numerical reference: `0.0384049795708861` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 1.32e-12.
The fastest median fit was PyEnsmallen at 211.0347 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 0.0384049795661 | 4.9796e-06 | yes | 244.734750 | 239.136166 / 244.734750 / 248.892416 | 42.279292 |
| [PyFixest](fit_pyfixest.py) | 0.0384049795661 | 4.9796e-06 | yes | 398.343125 | 398.343125 / 386.379292 / 417.641708 | 43.522167 |
| [Crabbymetrics](fit_crabbymetrics.py) | 0.0384049795674 | 4.9796e-06 | yes | 38876.836709 | 38825.910792 / 40849.100791 / 38876.836709 | 34.462584 |
| [Native Rust](main.rs) | 0.0384049795661 | 4.9796e-06 | yes | 241.935209 | 242.960583 / 241.935209 / 238.867583 | 590.030333 |
| [PyEnsmallen](fit_pyensmallen.py) | 0.0384049795661 | 4.9796e-06 | yes | **211.034708** | 214.319208 / 211.034708 / 210.871500 | 42.274666 |
| [Native C++](main.cpp) | 0.0384049795662 | 4.9796e-06 | yes | 464.379125 | 462.763125 / 464.379125 / 470.350583 | 293.046084 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 12
.venv/bin/python tools/run.py aeraej-12
```

The runner checks `private/inputs/aeraej-12.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine pyensmallen` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `f345370d1f5b88d6203cb2f5e44e498c997eb22e918fa22ac13b88ecdbd0523a`
