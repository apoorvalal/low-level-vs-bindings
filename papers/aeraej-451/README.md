# Commercial Imperialism? Political Influence and Trade During the Cold War

Daniel Berger; William Easterly; Nathan Nunn; Shanker Satyanath (2013) · [DOI: 10.1257/aer.103.2.863](https://doi.org/10.1257/aer.103.2.863)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-451) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 1 Col · headline

**USinfluence** (`x0`) · Printed paper or manuscript: **0.293** · absolute tolerance: **0.0005**.

```text
ln_COW_importsUSA ~ USinfluence + RUSinfluence + ln_per_capita_income + new_leader_dum + year_in_office + cgv_democracy + x1 + x2 + x3 + x4 + x5 | isocode + year
```

4,149 design rows from 4,149 source observations. Regressor columns: 11. Fixed-effect dimensions: 2. Unit weights.

Source: Table 1, column 3, US influence on log normalized imports from the US, N=4,149 (AER). https://economics.ubc.ca/wp-content/uploads/sites/38/2022/01/nathannunn-Commercial-Imperialism.pdf#page=12

Separate numerical reference: `0.29333880257889` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 2.78e-15.
The fastest median fit was Native Rust at 1.8290 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 0.293338802579 | 0.0003388 | yes | 6.916375 | 6.916375 / 6.904875 / 7.537917 | 1.099375 |
| [PyFixest](fit_pyfixest.py) | 0.293338802579 | 0.0003388 | yes | 8.401208 | 8.401208 / 8.002458 / 8.825083 | 1.006375 |
| [Crabbymetrics](fit_crabbymetrics.py) | 0.293338802579 | 0.0003388 | yes | 20.598959 | 21.143416 / 20.598959 / 19.642625 | 1.399500 |
| [Native Rust](main.rs) | 0.293338802579 | 0.0003388 | yes | **1.829042** | 1.821834 / 1.858000 / 1.829042 | 2.479875 |
| [PyEnsmallen](fit_pyensmallen.py) | 0.293338802579 | 0.0003388 | yes | 6.781542 | 6.781542 / 6.757250 / 6.826250 | 1.048166 |
| [Native C++](main.cpp) | 0.293338802579 | 0.0003388 | yes | 3.520417 | 3.541458 / 3.520417 / 3.487209 | 2.383166 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 451
.venv/bin/python tools/run.py aeraej-451
```

The runner checks `private/inputs/aeraej-451.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `71a6173676e096a983ee02fe168d2dee361c761fb7a564669256e164513ad683`
