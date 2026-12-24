# The Dynamic Consequences of State Building: Evidence from the French Revolution

Cedric Chambru; Emeric Henry; Benjamin Marx (2024) · [DOI: 10.1257/aer.20220110](https://doi.org/10.1257/aer.20220110)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-243) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 9 · t9a_c1

**chefLieuFinal** (`x0`) · Indexed table value: **0.1679** · absolute tolerance: **5e-05**.

```text
cadastre_1815 ~ chefLieuFinal + closeTreat + candidate + superficie + area2 + altitudeminm + altitudemaxm + lat_dd + long_dd + eveche + recette + subdeleg + baillage + lpop1793 + lpop1800 + prox_dept_centroid + mkt_access_low + wheat_20k | departement
```

3,044 design rows from 3,044 source observations. Regressor columns: 18. Fixed-effect dimensions: 1. Unit weights.

Source: DiD Replication Library, aeraej-243, Table 9 · t9a_c1; archived headline value.

Separate numerical reference: `0.167862909721992` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 1.37e-14.
The fastest median fit was Native C++ at 0.6037 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 0.167862909722 | 3.709e-05 | yes | 1.037583 | 1.085125 / 1.037583 / 1.014291 | 1.381167 |
| [PyFixest](fit_pyfixest.py) | 0.167862909722 | 3.709e-05 | yes | 5.610958 | 5.610958 / 5.655166 / 5.520208 | 1.041417 |
| [Crabbymetrics](fit_crabbymetrics.py) | 0.167862909722 | 3.709e-05 | yes | 4.553125 | 4.691000 / 4.553125 / 4.426542 | 1.145125 |
| [Native Rust](main.rs) | 0.167862909722 | 3.709e-05 | yes | 0.809000 | 0.809000 / 0.942791 / 0.798375 | 2.045417 |
| [PyEnsmallen](fit_pyensmallen.py) | 0.167862909722 | 3.709e-05 | yes | 0.842542 | 0.866250 / 0.842542 / 0.838000 | 1.120833 |
| [Native C++](main.cpp) | 0.167862909722 | 3.709e-05 | yes | **0.603667** | 0.592208 / 0.607167 / 0.603667 | 2.117625 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 243
.venv/bin/python tools/run.py aeraej-243
```

The runner checks `private/inputs/aeraej-243.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine cpp` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `5a91548b6140c6f6ae83f91bf83d9dab078058e82c64d845fe1ac76872813e80`
