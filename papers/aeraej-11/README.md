# Provider Supply, Utilization, and Infant Health: Evidence from a Physician Distribution Policy

Bladimir Carrillo; Jose Feres (2019) · [DOI: 10.1257/pol.20170619](https://doi.org/10.1257/pol.20170619)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-11) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 2 · t2_c5_headline

**POLICY** (`x0`) · Indexed table value: **0.116** · absolute tolerance: **0.0005**.

```text
physician_cpta ~ POLICY + i(UF, date) + bolsafamilia:date + spending_education:date + spending_sanitation_health:date + medico_preMPP:date + GDP_cpta:date + lnPopulation2010:date + Iliteracy_rate2010:date + indigenous_share2010:date + gini2010:date + unemployment_rate2010:date + rural_population_share2010:date + municipality_area:date + altitude_100:date + distance_to_capital:date + temperature:date + rainfall:date + amazonia_legal:date + semiarido:date | codigo + date
```

285,012 design rows from 285,012 source observations. Regressor columns: 43. Fixed-effect dimensions: 2. Unit weights.

Source: DiD Replication Library, aeraej-11, Table 2 · t2_c5_headline; archived headline value.

Separate numerical reference: `0.115942387567744` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 2.56e-13.
The fastest median fit was PyFixest at 323.6777 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 0.115942387567 | 5.7612e-05 | yes | 491.430875 | 487.400750 / 491.430875 / 491.630875 | 45.329125 |
| [PyFixest](fit_pyfixest.py) | 0.115942387567 | 5.7612e-05 | yes | **323.677709** | 339.606834 / 323.677709 / 322.446541 | 60.546500 |
| [Crabbymetrics](fit_crabbymetrics.py) | 0.115942387568 | 5.7612e-05 | yes | 7161.702625 | 7161.702625 / 7178.631916 / 7152.407791 | 44.578833 |
| [Native Rust](main.rs) | 0.115942387567 | 5.7612e-05 | yes | 370.801375 | 370.801375 / 369.641875 / 372.136000 | 361.275792 |
| [PyEnsmallen](fit_pyensmallen.py) | 0.115942387567 | 5.7612e-05 | yes | 399.808375 | 399.808375 / 402.097125 / 397.227708 | 43.867166 |
| [Native C++](main.cpp) | 0.115942387567 | 5.7612e-05 | yes | 379.226875 | 379.226875 / 381.435875 / 378.328125 | 392.364709 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 11
.venv/bin/python tools/run.py aeraej-11
```

The runner checks `private/inputs/aeraej-11.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine pyfixest` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `a45851b2dba3b8ff04f16469618f9bf8faa4ff7d141724da42c03b131ec1747a`
