# Compulsory Licensing: Evidence from the Trading with the Enemy Act

Petra Moser; Alessandra Voena (2012) · [DOI: 10.1257/aer.102.1.396](https://doi.org/10.1257/aer.102.1.396)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-56) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 2 · t2_c1_headline

**treat** (`x0`) · Indexed table value: **0.173** · absolute tolerance: **0.0005**.

```text
count_usa ~ treat + count_for_2 | class_id + grant_year
```

456,624 design rows from 456,624 source observations. Regressor columns: 2. Fixed-effect dimensions: 2. Unit weights.

The 63 exhaustive patent-year indicators sum to one. Absorbing grant year jointly with class removes the redundant direction while preserving the treatment slope.

Source: DiD Replication Library, aeraej-56, Table 2 · t2_c1_headline; archived headline value.

Separate numerical reference: `0.173164608952272` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 9.87e-13.
The fastest median fit was Native C++ at 23.8921 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 0.173164608949 | 0.00016461 | yes | 30.033959 | 30.667458 / 29.955500 / 30.033959 | 11.438583 |
| [PyFixest](fit_pyfixest.py) | 0.173164608949 | 0.00016461 | yes | 60.330000 | 60.330000 / 61.361292 / 60.111916 | 10.152875 |
| [Crabbymetrics](fit_crabbymetrics.py) | 0.17316460895 | 0.00016461 | yes | 179.630166 | 182.955958 / 179.630166 / 178.101875 | 10.922334 |
| [Native Rust](main.rs) | 0.173164608949 | 0.00016461 | yes | 29.859875 | 29.887750 / 29.859875 / 29.842958 | 103.148375 |
| [PyEnsmallen](fit_pyensmallen.py) | 0.173164608949 | 0.00016461 | yes | 35.563541 | 35.595791 / 35.544541 / 35.563541 | 10.955958 |
| [Native C++](main.cpp) | 0.173164608949 | 0.00016461 | yes | **23.892125** | 23.961458 / 23.892125 / 23.804667 | 48.233000 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 56
.venv/bin/python tools/run.py aeraej-56
```

The runner checks `private/inputs/aeraej-56.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine cpp` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `2ee9be81ac5f7df8495ab72932af60e6739f71285ad244ff610f0c0a856a2fed`
