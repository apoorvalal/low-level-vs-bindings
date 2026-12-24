# Illegal Immigration, State Law, and Deterrence

Mark Hoekstra; Sandra Orozco-Aleman (2017) · [DOI: 10.1257/pol.20150100](https://doi.org/10.1257/pol.20150100)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-106) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 3 · t3_c1_panelA

**post** (`x0`) · Indexed table value: **-0.074** · absolute tolerance: **0.0005**.

```text
citywork_ar ~ post + post_post
```

16,122 design rows from 16,122 source observations. Regressor columns: 3. Fixed-effect dimensions: 0. Unit weights.

Source: DiD Replication Library, aeraej-106, Table 3 · t3_c1_panelA; archived headline value.

Separate numerical reference: `-0.0735111138661942` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 2.75e-14.
The fastest median fit was Native Rust at 0.1294 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | -0.0735111138662 | 0.00048889 | yes | 0.618459 | 0.642458 / 0.618459 / 0.600417 | 1.101959 |
| [PyFixest](fit_pyfixest.py) | -0.0735111138662 | 0.00048889 | yes | 3.728500 | 3.769166 / 3.728500 / 3.649625 | 1.094500 |
| [Crabbymetrics](fit_crabbymetrics.py) | -0.0735111138662 | 0.00048889 | yes | 1.138792 | 1.135833 / 1.138792 / 1.142375 | 0.868666 |
| [Native Rust](main.rs) | -0.0735111138662 | 0.00048889 | yes | **0.129375** | 0.158291 / 0.129375 / 0.129333 | 3.799916 |
| [PyEnsmallen](fit_pyensmallen.py) | -0.0735111138662 | 0.00048889 | yes | 1.085666 | 1.102167 / 1.085666 / 1.050917 | 0.791542 |
| [Native C++](main.cpp) | -0.0735111138662 | 0.00048889 | yes | 1.595583 | 1.605208 / 1.585625 / 1.595583 | 1.316417 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 106
.venv/bin/python tools/run.py aeraej-106
```

The runner checks `private/inputs/aeraej-106.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `715df144acb9327fcb777d67b6ea9ade128b6e0c6bb32a1020b1d5b6aabe2de5`
