# Landmines and Spatial Development

Chiovelli et al. (2025) · [DOI: 10.3982/ECTA17951](https://doi.org/10.3982/ECTA17951)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#hull-21) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## S21-P010 · LANDMINES-T2-C5-FULL-DMSP-RAW

**full clearance (imputation ATT)** (`x0`) · Printed paper or manuscript: **0.048** · absolute tolerance: **0.0005**.

```text
Lit (raw DMSP) ~ geography × year | locality + province × year on untreated rows; mean treated residual
```

14,324 design rows from 19,814 source observations. Regressor columns: 379. Fixed-effect dimensions: 2.

BJS imputation on 19,814 locality-years. Regress the 14,322 untreated observations plus two contrast rows that encode the average of 5,492 treated residuals. The archive’s tight-tolerance reference is 0.0482499551; the original Stata fit was 0.0482507689. Both round to 0.048. Construction of the contrast and the geographic basis precedes timing.

Source: Main-text Table II (accepted-draft Table 2), column 5; Hull archive S21-P010

Separate numerical reference: `0.04824995506273315` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 3.68e-16.
The fastest median fit was Native Rust at 802.6583 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 0.0482499550627 | 0.00024996 | yes | 1845.786541 | 1845.786541 / 1841.412833 / 1872.489542 | 64.985208 |
| [PyFixest](fit_pyfixest.py) | 0.0482499550627 | 0.00024996 | yes | 873.605750 | 873.605750 / 887.822584 / 860.913125 | 75.735250 |
| [Crabbymetrics](fit_crabbymetrics.py) | 0.0482499550627 | 0.00024996 | yes | 17604.940166 | 17938.854041 / 17604.940166 / 16482.061750 | 58.269875 |
| [Native Rust](main.rs) | 0.0482499550627 | 0.00024996 | yes | **802.658333** | 781.859750 / 816.046250 / 802.658333 | 99.775709 |
| [PyEnsmallen](fit_pyensmallen.py) | 0.0482499550627 | 0.00024996 | yes | 1814.691500 | 1814.691500 / 1805.479542 / 1820.221375 | 67.360042 |
| [Native C++](main.cpp) | 0.0482499550627 | 0.00024996 | yes | 1236.709125 | 1291.087459 / 1236.709125 / 1232.280000 | 130.681708 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[Hull extractor](../../hull/extract.py) · requires the [original archive and prepared tables](../../hull/). See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
../.venv/bin/python hull/extract.py
.venv/bin/python tools/run.py hull-21
```

The runner checks `private/inputs/hull-21.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `a7d470d5851abe8db8b252bbc031769008c741b7131855c1a6d4e1bcf739a5a7`
