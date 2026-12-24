# Rebel on the Canal: Disrupted Trade Access and Social Conflict in China, 1650-1911

Yiming Cao; Shuo Chen (2022) · [DOI: 10.1257/aer.20201283](https://doi.org/10.1257/aer.20201283)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-150) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 3 · t3_c1

**interaction1** (`x0`) · Indexed table value: **0.038** · absolute tolerance: **0.0005**.

```text
ashonset_cntypop1600 ~ interaction1 | OBJECTID + year_factor
```

137,812 design rows from 137,812 source observations; the reference lists 140,432 observations. Regressor columns: 1. Fixed-effect dimensions: 2. Unit weights.

The indexed sample is 140,432 versus 137,812 fitted rows. This is a coefficient comparison only.

Source: DiD Replication Library, aeraej-150, Table 3 · t3_c1; archived headline value.

Separate numerical reference: `0.0376985201550389` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 1.48e-14.
The fastest median fit was Native C++ at 4.4980 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 0.0376985201551 | 0.00030148 | yes | 5.271542 | 5.243750 / 5.271542 / 5.337166 | 5.546125 |
| [PyFixest](fit_pyfixest.py) | 0.0376985201551 | 0.00030148 | yes | 17.443375 | 17.032167 / 17.449583 / 17.443375 | 5.494375 |
| [Crabbymetrics](fit_crabbymetrics.py) | 0.0376985201551 | 0.00030148 | yes | 42.442542 | 42.442542 / 43.691292 / 39.933334 | 5.620500 |
| [Native Rust](main.rs) | 0.0376985201551 | 0.00030148 | yes | 5.825834 | 5.831541 / 5.825834 / 5.631709 | 28.737250 |
| [PyEnsmallen](fit_pyensmallen.py) | 0.0376985201551 | 0.00030148 | yes | 5.827542 | 5.859875 / 5.822000 / 5.827542 | 5.571042 |
| [Native C++](main.cpp) | 0.0376985201551 | 0.00030148 | yes | **4.498000** | 4.501250 / 4.498000 / 4.492541 | 12.386083 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 150
.venv/bin/python tools/run.py aeraej-150
```

The runner checks `private/inputs/aeraej-150.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine cpp` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `43b8473fce7d8d918a3c0ea8745aaeecc153ccb19ae927a87ae4408d3c50ea6b`
