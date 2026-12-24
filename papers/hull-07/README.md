# The Arrival of Fast Internet and Employment in Africa

Hjort and Poulsen (2019) · [DOI: 10.1257/aer.20161385](https://doi.org/10.1257/aer.20161385)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#hull-07) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## S07-P001 · FIA-T2-C1

**cable × connected** (`x0`) · Printed paper or manuscript: **0.354** · absolute tolerance: **0.0005**.

```text
asinh(internet speed) ~ cable × connected | location + country × year
```

2,533 design rows from 2,533 source observations. Regressor columns: 1. Fixed-effect dimensions: 2.

The country code NA denotes Namibia. Reading the original file literally preserves all 20 of these observations in the country-by-year effects.

Source: Table 2 column 1; Hull archive S07-P001

Separate numerical reference: `0.3544581091071933` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 1.17e-15.
The fastest median fit was Native Rust at 0.2879 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 0.354458109107 | 0.00045811 | yes | 1.138333 | 1.144000 / 1.138333 / 1.076458 | 0.768250 |
| [PyFixest](fit_pyfixest.py) | 0.354458109107 | 0.00045811 | yes | 4.263042 | 4.263042 / 4.415791 / 4.080083 | 0.462042 |
| [Crabbymetrics](fit_crabbymetrics.py) | 0.354458109107 | 0.00045811 | yes | 4.062083 | 4.152292 / 4.062083 / 4.061167 | 0.740208 |
| [Native Rust](main.rs) | 0.354458109107 | 0.00045811 | yes | **0.287875** | 0.290458 / 0.281167 / 0.287875 | 0.761916 |
| [PyEnsmallen](fit_pyensmallen.py) | 0.354458109107 | 0.00045811 | yes | 1.097584 | 1.114875 / 1.097584 / 1.087958 | 0.476417 |
| [Native C++](main.cpp) | 0.354458109107 | 0.00045811 | yes | 0.533917 | 0.533917 / 0.532750 / 0.534625 | 0.366250 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[Hull extractor](../../hull/extract.py) · requires the [original archive and prepared tables](../../hull/). See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
../.venv/bin/python hull/extract.py
.venv/bin/python tools/run.py hull-07
```

The runner checks `private/inputs/hull-07.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `ddabaa7c4a696fa5f32a5072cd424bb1098a2d4c4ad25a1f5a07cc96a0aff3eb`
