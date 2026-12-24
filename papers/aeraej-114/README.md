# Acquisitions, Productivity, and Profitability: Evidence from the Japanese Cotton Spinning Industry

Serguey Braguinsky; Atsushi Ohyama; Tetsuji Okazaki; Chad Syverson (2015) · [DOI: 10.1257/aer.20140150](https://doi.org/10.1257/aer.20140150)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-114) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 3 · t3_c1_tfp

**after_case_treated** (`x0`) · Printed paper or manuscript: **0.091** · absolute tolerance: **0.0005**.

```text
tfp_avg ~ after_case + treated + after_case_treated | case_year + year
```

999 design rows from 999 source observations; the reference lists 1,487 observations. Regressor columns: 3. Fixed-effect dimensions: 2. Unit weights.

Source: Table 3, column 1: after acquisition × acquired plant, TFPQ, all acquisitions (Syverson’s posted manuscript). Table N=1,487; archive N=999 case-group cells. Coefficient check only. https://faculty.chicagobooth.edu/-/media/faculty/chad-syverson/acquisitions.pdf#page=42

Separate numerical reference: `0.0906568116139891` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 2.36e-16.
The fastest median fit was Native Rust at 0.2492 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 0.0906568116139 | 0.00034319 | yes | 2.632416 | 2.644709 / 2.627209 / 2.632416 | 0.629834 |
| [PyFixest](fit_pyfixest.py) | 0.0906568116139 | 0.00034319 | yes | 4.924416 | 5.182750 / 4.924416 / 4.841042 | 0.614917 |
| [Crabbymetrics](fit_crabbymetrics.py) | 0.0906568116139 | 0.00034319 | yes | 1.239583 | 1.290625 / 1.239583 / 1.213542 | 0.425000 |
| [Native Rust](main.rs) | 0.0906568116139 | 0.00034319 | yes | **0.249209** | 0.254333 / 0.247084 / 0.249209 | 0.343375 |
| [PyEnsmallen](fit_pyensmallen.py) | 0.0906568116139 | 0.00034319 | yes | 2.617292 | 2.658667 / 2.617292 / 2.603375 | 0.465750 |
| [Native C++](main.cpp) | 0.0906568116139 | 0.00034319 | yes | 1.092500 | 1.181125 / 1.092500 / 1.042334 | 0.181208 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 114
.venv/bin/python tools/run.py aeraej-114
```

The runner checks `private/inputs/aeraej-114.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `963e51b3a6bff13225286395707f953de7a0dde02656b6ff47243d4836169ac9`
