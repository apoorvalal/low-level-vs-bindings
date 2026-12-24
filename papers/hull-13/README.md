# Ideology and Performance in Public Organizations

Spenkuch et al. (2023) · [DOI: 10.3982/ECTA20355](https://doi.org/10.3982/ECTA20355)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#hull-13) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## S13-P003 · IPPO-T3-C5-TRANSFER-SES

**aligned_pres** (`x0`) · Printed paper or manuscript: **0.0000** · absolute tolerance: **5e-05**.

```text
Transfer away from D.C. (SES sample) ~ aligned_pres | worker + quarter
```

146,434 design rows from 146,434 source observations. Regressor columns: 1. Fixed-effect dimensions: 2.

The printed estimate rounds to zero. The archive provides a nonzero unrounded reference.

Source: Main-text Table III column (5); Hull archive S13-P003

Separate numerical reference: `4.315933321839627e-05` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 5.48e-18.
The fastest median fit was Native Rust at 16.0873 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 4.31593332184e-05 | 4.3159e-05 | yes | 165.349125 | 165.384791 / 165.286458 / 165.349125 | 6.572708 |
| [PyFixest](fit_pyfixest.py) | 4.31593332184e-05 | 4.3159e-05 | yes | 125.090208 | 135.067000 / 125.090208 / 124.017167 | 6.957250 |
| [Crabbymetrics](fit_crabbymetrics.py) | 4.31593332184e-05 | 4.3159e-05 | yes | 932.987833 | 951.552625 / 887.842375 / 932.987833 | 5.810083 |
| [Native Rust](main.rs) | 4.31593332184e-05 | 4.3159e-05 | yes | **16.087333** | 16.157417 / 16.076500 / 16.087333 | 32.621666 |
| [PyEnsmallen](fit_pyensmallen.py) | 4.31593332184e-05 | 4.3159e-05 | yes | 168.058125 | 168.058125 / 169.686250 / 167.959041 | 5.678291 |
| [Native C++](main.cpp) | 4.31593332184e-05 | 4.3159e-05 | yes | 105.921000 | 105.921000 / 110.010500 / 105.079625 | 12.912041 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[Hull extractor](../../hull/extract.py) · requires the [original archive and prepared tables](../../hull/). See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
../.venv/bin/python hull/extract.py
.venv/bin/python tools/run.py hull-13
```

The runner checks `private/inputs/hull-13.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `712b332e26e2c7ebd99daa4c3631ca1b5ff01453ed9dcc5af576eecafb7a43a3`
