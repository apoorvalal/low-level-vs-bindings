# The Power of Political Voice: Women's Political Representation and Crime in India

Lakshmi Iyer; Anandi Mani; Prachi Mishra; Petia Topalova (2012) · [DOI: 10.1257/app.4.4.165](https://doi.org/10.1257/app.4.4.165)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-120) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 3 · t3_c1

**postwres** (`x0`) · Indexed table value: **0.365** · absolute tolerance: **0.0005**.

```text
lpcr_womtot ~ postwres | stateid + year
```

391 design rows from 391 source observations. Regressor columns: 1. Fixed-effect dimensions: 2. Unit weights.

Source: DiD Replication Library, aeraej-120, Table 3 · t3_c1; archived headline value.

Separate numerical reference: `0.365106705758518` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 1.11e-16.
The fastest median fit was Native C++ at 0.0158 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 0.365106705759 | 0.00010671 | yes | 0.185917 | 0.213958 / 0.185917 / 0.180750 | 0.369541 |
| [PyFixest](fit_pyfixest.py) | 0.365106705759 | 0.00010671 | yes | 3.453167 | 3.618333 / 3.289375 / 3.453167 | 0.395250 |
| [Crabbymetrics](fit_crabbymetrics.py) | 0.365106705759 | 0.00010671 | yes | 0.276959 | 0.356042 / 0.276959 / 0.241583 | 0.616584 |
| [Native Rust](main.rs) | 0.365106705759 | 0.00010671 | yes | 0.023042 | 0.025791 / 0.023042 / 0.022125 | 0.158000 |
| [PyEnsmallen](fit_pyensmallen.py) | 0.365106705759 | 0.00010671 | yes | 0.177917 | 0.191041 / 0.177917 / 0.174333 | 0.411875 |
| [Native C++](main.cpp) | 0.365106705759 | 0.00010671 | yes | **0.015834** | 0.017708 / 0.014750 / 0.015834 | 0.075416 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 120
.venv/bin/python tools/run.py aeraej-120
```

The runner checks `private/inputs/aeraej-120.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine cpp` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `834fb33644a5ee65479fdcf8bc9c2c0688c9b23f378e6eb4346e7c4cd0ab2e26`
