# Conflict and the Persistence of Ethnic Bias

Moses Shayo; Asaf Zussman (2017) · [DOI: 10.1257/app.20160220](https://doi.org/10.1257/app.20160220)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-5) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 2 · t2_all_base_aj_ap

**aj_ap** (`x0`) · Indexed table value: **0.169** · absolute tolerance: **0.0005**.

```text
outcome1or2 ~ ap + aj + aj_ap + period + ap_post + aj_post + aj_ap_post | court
```

3,153 design rows from 3,153 source observations. Regressor columns: 7. Fixed-effect dimensions: 1. Unit weights.

Source: DiD Replication Library, aeraej-5, Table 2 · t2_all_base_aj_ap; archived headline value.

Separate numerical reference: `0.168523618589892` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 1.06e-14.
The fastest median fit was Native C++ at 0.2535 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 0.16852361859 | 0.00047638 | yes | 0.590166 | 0.641667 / 0.590166 / 0.584750 | 0.818375 |
| [PyFixest](fit_pyfixest.py) | 0.16852361859 | 0.00047638 | yes | 4.547125 | 5.057500 / 4.547125 / 4.317125 | 0.612458 |
| [Crabbymetrics](fit_crabbymetrics.py) | 0.16852361859 | 0.00047638 | yes | 2.879375 | 2.975708 / 2.855334 / 2.879375 | 0.627917 |
| [Native Rust](main.rs) | 0.16852361859 | 0.00047638 | yes | 0.472833 | 0.472833 / 0.397292 / 0.493500 | 1.228583 |
| [PyEnsmallen](fit_pyensmallen.py) | 0.16852361859 | 0.00047638 | yes | 0.582208 | 0.634458 / 0.575875 / 0.582208 | 0.894375 |
| [Native C++](main.cpp) | 0.16852361859 | 0.00047638 | yes | **0.253542** | 0.253542 / 0.253625 / 0.252416 | 0.626208 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 5
.venv/bin/python tools/run.py aeraej-5
```

The runner checks `private/inputs/aeraej-5.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine cpp` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `0a77e4264ba0fa7e338cf156e688a0070455cc264d9a0b5d715863cdeafad8d2`
