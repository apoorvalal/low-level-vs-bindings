# Professors in Core Science Fields Are Not Always Biased against Women: Evidence from France

Thomas Breda; Son Thierry Ly (2015) · [DOI: 10.1257/app.20140022](https://doi.org/10.1257/app.20140022)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-86) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table III · t3_c1

**F_indmat_MCF** (`x0`) · Indexed table value: **-0.297** · absolute tolerance: **0.0005**.

```text
Dpctnote ~ F_indmat_MCF | id + cXm_annee
```

11,196 design rows from 11,196 source observations. Regressor columns: 1. Fixed-effect dimensions: 2. Unit weights.

Source: DiD Replication Library, aeraej-86, Table III · t3_c1; archived headline value.

Separate numerical reference: `-0.296688103807672` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 1.05e-15.
The fastest median fit was Native C++ at 1.0031 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | -0.296688103808 | 0.0003119 | yes | 1.549125 | 1.543208 / 1.549125 / 1.557042 | 0.919333 |
| [PyFixest](fit_pyfixest.py) | -0.296688103808 | 0.0003119 | yes | 5.041583 | 5.328292 / 5.041583 / 4.924583 | 0.900667 |
| [Crabbymetrics](fit_crabbymetrics.py) | -0.296688103808 | 0.0003119 | yes | 20.087583 | 20.087583 / 20.929875 / 19.818583 | 1.176750 |
| [Native Rust](main.rs) | -0.296688103808 | 0.0003119 | yes | 1.516583 | 1.516792 / 1.516583 / 1.513000 | 3.605084 |
| [PyEnsmallen](fit_pyensmallen.py) | -0.296688103808 | 0.0003119 | yes | 1.546750 | 1.546750 / 1.563333 / 1.544375 | 1.198583 |
| [Native C++](main.cpp) | -0.296688103808 | 0.0003119 | yes | **1.003125** | 1.003125 / 1.003125 / 1.003542 | 1.775666 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 86
.venv/bin/python tools/run.py aeraej-86
```

The runner checks `private/inputs/aeraej-86.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine cpp` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `704e9b6cabe98b7706a1e69cbcbb76746c7e452f80955a71589120917489b9fe`
