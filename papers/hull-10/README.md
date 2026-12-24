# Leadership in Social Movements: Evidence from the “Forty-Eighters” in the Civil War

Dippel and Heblich (2021) · [DOI: 10.1257/aer.20191137](https://doi.org/10.1257/aer.20191137)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#hull-10) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## S10-P001 · paper_c1d607ca2b0f194bccaf989b_table4_col2

**Forty-Eighter presence** (`x0`) · Printed paper or manuscript: **0.131** · absolute tolerance: **0.0005**.

```text
German-language newspaper ~ current presence | town + state × year
```

5,376 design rows from 5,376 source observations. Regressor columns: 1. Fixed-effect dimensions: 2.

Source: Equation (2); Table 4, column (2); Hull archive S10-P001

Separate numerical reference: `0.1305152855826149` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 6.11e-16.
The fastest median fit was Native C++ at 0.1935 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 0.130515285583 | 0.00048471 | yes | 0.399125 | 0.487958 / 0.399125 / 0.379708 | 0.753041 |
| [PyFixest](fit_pyfixest.py) | 0.130515285583 | 0.00048471 | yes | 4.077708 | 4.172584 / 4.077708 / 3.947916 | 0.549792 |
| [Crabbymetrics](fit_crabbymetrics.py) | 0.130515285583 | 0.00048471 | yes | 2.898292 | 2.898292 / 2.815083 / 3.039125 | 0.508209 |
| [Native Rust](main.rs) | 0.130515285583 | 0.00048471 | yes | 0.460375 | 0.460375 / 0.458667 / 0.463125 | 1.482416 |
| [PyEnsmallen](fit_pyensmallen.py) | 0.130515285583 | 0.00048471 | yes | 0.404083 | 0.430666 / 0.404083 / 0.399292 | 0.796333 |
| [Native C++](main.cpp) | 0.130515285583 | 0.00048471 | yes | **0.193458** | 0.198959 / 0.193458 / 0.187042 | 0.508125 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[Hull extractor](../../hull/extract.py) · requires the [original archive and prepared tables](../../hull/). See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
../.venv/bin/python hull/extract.py
.venv/bin/python tools/run.py hull-10
```

The runner checks `private/inputs/hull-10.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine cpp` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `4dbd88d74771c00f9261a8a8df20642aa4cbb3f29cc83db09ff41156c7cda63a`
