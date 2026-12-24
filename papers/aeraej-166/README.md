# Water Pollution Progress at Borders: The Role of Changes in China's Political Promotion Incentives

Matthew E. Kahn; Pei Li; Daxuan Zhao (2015) · [DOI: 10.1257/pol.20130367](https://doi.org/10.1257/pol.20130367)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-166) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 3 · t3_c2

**bypost06** (`x0`) · Indexed table value: **-2.01** · absolute tolerance: **0.005**.

```text
cod ~ bypost06 + gdpg + gdpp + temperature + lightbuffer5km | station + year
```

3,377 design rows from 3,377 source observations; the reference lists 3,372 observations. Regressor columns: 5. Fixed-effect dimensions: 2. Unit weights.

The indexed sample is 3,372 versus 3,377 fitted rows. This is a coefficient comparison only.

Source: DiD Replication Library, aeraej-166, Table 3 · t3_c2; archived headline value.

Separate numerical reference: `-2.01218728650876` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 2.62e-14.
The fastest median fit was Native Rust at 0.7742 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | -2.01218728651 | 0.0021873 | yes | 1.965500 | 1.973416 / 1.965500 / 1.950667 | 0.737125 |
| [PyFixest](fit_pyfixest.py) | -2.01218728651 | 0.0021873 | yes | 4.750000 | 4.846250 / 4.750000 / 4.585625 | 0.992875 |
| [Crabbymetrics](fit_crabbymetrics.py) | -2.01218728651 | 0.0021873 | yes | 4.652208 | 4.652208 / 4.553333 / 4.739417 | 0.729292 |
| [Native Rust](main.rs) | -2.01218728651 | 0.0021873 | yes | **0.774209** | 0.769334 / 0.774209 / 0.775125 | 1.471000 |
| [PyEnsmallen](fit_pyensmallen.py) | -2.01218728651 | 0.0021873 | yes | 1.975458 | 1.995334 / 1.975458 / 1.929875 | 1.021125 |
| [Native C++](main.cpp) | -2.01218728651 | 0.0021873 | yes | 0.835625 | 0.822584 / 0.835625 / 0.838666 | 1.045750 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 166
.venv/bin/python tools/run.py aeraej-166
```

The runner checks `private/inputs/aeraej-166.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `1d03e340d618e36fc234ec5d148f5d4d2b685ac6f6321ffee7d34805a0b3c3aa`
