# Does Vertical Integration Decrease Prices? Evidence from the Paramount Antitrust Case of 1948

Ricard Gil (2015) · [DOI: 10.1257/pol.20120245](https://doi.org/10.1257/pol.20120245)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-112) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 4, col 1 · t4_c1_vit

**vit** (`x0`) · Indexed table value: **-0.029** · absolute tolerance: **0.0005**.

```text
highprice ~ vi + viet + vit + t + tv + vi_theater_share + hhi | theaterid
```

2,683 design rows from 2,683 source observations; the reference lists 2,685 observations. Regressor columns: 7. Fixed-effect dimensions: 1. Unit weights.

The target is vit, the trend interaction, rather than the level coefficient vi. The indexed sample is 2,685 versus 2,683 fitted rows. This is a coefficient comparison only.

Source: DiD Replication Library, aeraej-112, Table 4, col 1 · t4_c1_vit; archived headline value.

Separate numerical reference: `-0.0290843831903583` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 2.95e-16.
The fastest median fit was Native C++ at 0.1963 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | -0.0290843831904 | 8.4383e-05 | yes | 0.545250 | 0.589584 / 0.545250 / 0.530541 | 1.089167 |
| [PyFixest](fit_pyfixest.py) | -0.0290843831904 | 8.4383e-05 | yes | 4.609500 | 4.700167 / 4.455959 / 4.609500 | 0.798625 |
| [Crabbymetrics](fit_crabbymetrics.py) | -0.0290843831904 | 8.4383e-05 | yes | 1.715166 | 1.737333 / 1.715166 / 1.684292 | 0.642708 |
| [Native Rust](main.rs) | -0.0290843831904 | 8.4383e-05 | yes | 0.405375 | 0.406833 / 0.387416 / 0.405375 | 1.320208 |
| [PyEnsmallen](fit_pyensmallen.py) | -0.0290843831904 | 8.4383e-05 | yes | 0.529583 | 0.572542 / 0.529583 / 0.479375 | 0.710667 |
| [Native C++](main.cpp) | -0.0290843831904 | 8.4383e-05 | yes | **0.196333** | 0.196333 / 0.188625 / 0.224000 | 0.768125 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 112
.venv/bin/python tools/run.py aeraej-112
```

The runner checks `private/inputs/aeraej-112.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine cpp` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `b71e0f95709b447b6ca0a7eaace58fc6dafddb4f78264865788339da1ae0d1ff`
