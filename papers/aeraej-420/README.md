# Trade and Investment under Policy Uncertainty: Theory and Firm Evidence

Kyle Handley; Nuno Limao (2015) · [DOI: 10.1257/pol.20140068](https://doi.org/10.1257/pol.20140068)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-420) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 1, col. 1

**eu_10_post** (`x0`) · Printed paper or manuscript: **0.232** · absolute tolerance: **0.0005**.

```text
ln_total_all ~ eu_10_post + eu_es_post + ln_rgdp + ln_def + ln_ex | country + year
```

1,305 design rows from 1,305 source observations. Regressor columns: 5. Fixed-effect dimensions: 2. Unit weights.

Country and calendar-year dummies are represented by two sets of absorbed indicators.

Source: December 2014 author manuscript, Table 1, col. 1, EC10 × Post 86. https://www.econ.umd.edu/sites/www.econ.umd.edu/files/pubs/tpu_final.pdf

Separate numerical reference: `0.231879749344039` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 1.72e-15.
The fastest median fit was Native Rust at 0.2565 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 0.231879749344 | 0.00012025 | yes | 1.007959 | 1.008041 / 0.987667 / 1.007959 | 0.564083 |
| [PyFixest](fit_pyfixest.py) | 0.231879749344 | 0.00012025 | yes | 4.381042 | 4.515375 / 4.381042 / 4.276083 | 0.673000 |
| [Crabbymetrics](fit_crabbymetrics.py) | 0.231879749344 | 0.00012025 | yes | 2.221875 | 2.300084 / 2.221875 / 2.158542 | 0.510792 |
| [Native Rust](main.rs) | 0.231879749344 | 0.00012025 | yes | **0.256500** | 0.263417 / 0.256500 / 0.256458 | 0.601083 |
| [PyEnsmallen](fit_pyensmallen.py) | 0.231879749344 | 0.00012025 | yes | 0.990583 | 1.051875 / 0.990583 / 0.974625 | 0.771083 |
| [Native C++](main.cpp) | 0.231879749344 | 0.00012025 | yes | 0.369000 | 0.351917 / 0.377750 / 0.369000 | 0.457708 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 420
.venv/bin/python tools/run.py aeraej-420
```

The runner checks `private/inputs/aeraej-420.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `41577ae6873b1ee4aab5ebb5b1c6a5b42272e4ad4af5a085a09d47f1caf26473`
