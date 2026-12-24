# Indirect Savings from Public Procurement Centralization

Clarissa Lotti; Arieda Muço; Giancarlo Spagnolo; Tommaso Valletti (2024) · [DOI: 10.1257/pol.20220357](https://doi.org/10.1257/pol.20220357)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-147) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 2 · t2_c1

**post_consip** (`x0`) · Indexed table value: **-0.275** · absolute tolerance: **0.0005**.

```text
lprice ~ post_consip + quantity1 + quantity2 + quantity3 + quantity4 + quantity5 + quantity6 + quantity7 + quantity8 + quantity9 + quantity10 + quantity11 + quantity12 + quantity13 | id + goodid + month_year
```

3,101 design rows from 3,101 source observations; the reference lists 3,091 observations. Regressor columns: 14. Fixed-effect dimensions: 3. Unit weights.

The indexed sample is 3,091 versus 3,101 fitted rows. This is a coefficient comparison only.

Source: DiD Replication Library, aeraej-147, Table 2 · t2_c1; archived headline value.

Separate numerical reference: `-0.274970175888077` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 1.5e-15.
The fastest median fit was Native Rust at 4.9715 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | -0.274970175888 | 2.9824e-05 | yes | 20.452833 | 20.452833 / 20.403958 / 20.592959 | 1.188167 |
| [PyFixest](fit_pyfixest.py) | -0.274970175888 | 2.9824e-05 | yes | 14.345833 | 14.345833 / 14.332458 / 14.550917 | 0.897459 |
| [Crabbymetrics](fit_crabbymetrics.py) | -0.274970175888 | 2.9824e-05 | yes | 59.201500 | 59.201500 / 58.929375 / 60.065542 | 0.878042 |
| [Native Rust](main.rs) | -0.274970175888 | 2.9824e-05 | yes | **4.971500** | 4.824541 / 4.971500 / 5.186125 | 1.719250 |
| [PyEnsmallen](fit_pyensmallen.py) | -0.274970175888 | 2.9824e-05 | yes | 19.981208 | 19.981208 / 19.998792 / 19.977500 | 0.949541 |
| [Native C++](main.cpp) | -0.274970175888 | 2.9824e-05 | yes | 9.490083 | 9.471666 / 9.490083 / 9.565500 | 1.173917 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 147
.venv/bin/python tools/run.py aeraej-147
```

The runner checks `private/inputs/aeraej-147.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `715b6085fd3e5f865b33f34b71a2efa0ab94f8f13eeff29496472e157474e283`
