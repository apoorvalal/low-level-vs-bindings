# Does Abolishing User Fees Lead to Improved Health Status? Evidence from Post-Apartheid South Africa

Shinsuke Tanaka (2014) · [DOI: 10.1257/pol.6.3.282](https://doi.org/10.1257/pol.6.3.282)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-167) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 3 · t3_c5

**postXhigh** (`x0`) · Indexed table value: **0.638** · absolute tolerance: **0.0005**.

```text
waz ~ postXhigh + fedu + medu + hhsizep + ln_totminc + immuniz + non_clinic93 + age93_0 + age93_1 + age93_2 + age93_3 + age98_0 + age98_1 + age98_2 + age98_3 | clustnum
```

1,071 design rows from 1,071 source observations. Regressor columns: 14. Fixed-effect dimensions: 1. Unit weights.

Source: DiD Replication Library, aeraej-167, Table 3 · t3_c5; archived headline value.

Separate numerical reference: `0.638043613778262` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 5.55e-15.
The fastest median fit was Native C++ at 0.1603 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 0.638043613778 | 4.3614e-05 | yes | 0.524041 | 0.581458 / 0.524041 / 0.514500 | 0.785209 |
| [PyFixest](fit_pyfixest.py) | 0.638043613778 | 4.3614e-05 | yes | 4.455583 | 4.708000 / 4.455583 / 4.399958 | 0.558167 |
| [Crabbymetrics](fit_crabbymetrics.py) | 0.638043613778 | 4.3614e-05 | yes | 2.521167 | 2.571458 / 2.513000 / 2.521167 | 0.817958 |
| [Native Rust](main.rs) | 0.638043613778 | 4.3614e-05 | yes | 0.294625 | 0.295917 / 0.294625 / 0.275334 | 0.567125 |
| [PyEnsmallen](fit_pyensmallen.py) | 0.638043613778 | 4.3614e-05 | yes | 0.434791 | 0.464083 / 0.434791 / 0.433667 | 0.554041 |
| [Native C++](main.cpp) | 0.638043613778 | 4.3614e-05 | yes | **0.160334** | 0.167542 / 0.159459 / 0.160334 | 0.438667 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 167
.venv/bin/python tools/run.py aeraej-167
```

The runner checks `private/inputs/aeraej-167.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine cpp` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `820922016120ad0dadf0f050ed1c037a5e56749a52da9ca031794f128a401446`
