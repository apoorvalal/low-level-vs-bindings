# Synthetic Difference-in-Differences

Dmitry Arkhangelsky; Susan Athey; David A. Hirshberg; Guido W. Imbens; Stefan Wager (2021) · [DOI: 10.1257/aer.20190159](https://doi.org/10.1257/aer.20190159)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#cls-sdid21) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 1, DID column

**Proposition 99** (`x0`) · Printed paper or manuscript: **-27.3** · absolute tolerance: **0.05**.

```text
PacksPerCapita ~ treated | State + Year
```

1,209 design rows from 1,209 source observations. Regressor columns: 1. Fixed-effect dimensions: 2.

synthdid::california_prop99, 39 states, 1970–2000. Ordinary DiD comparator, 1989–2000 treated.

Source: July 2021 manuscript, Table 1, California cigarette sales. https://arxiv.org/pdf/1812.09970v4

Separate numerical reference: `-27.349111083615` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 9.59e-14.
The fastest median fit was Native C++ at 0.0444 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | -27.3491110836 | 0.049111 | yes | 0.256583 | 0.325542 / 0.256583 / 0.246750 | 0.894916 |
| [PyFixest](fit_pyfixest.py) | -27.3491110836 | 0.049111 | yes | 3.552958 | 3.777666 / 3.552958 / 3.412708 | 0.431250 |
| [Crabbymetrics](fit_crabbymetrics.py) | -27.3491110836 | 0.049111 | yes | 0.439625 | 0.538250 / 0.439625 / 0.426125 | 0.608709 |
| [Native Rust](main.rs) | -27.3491110836 | 0.049111 | yes | 0.056583 | 0.064583 / 0.056583 / 0.054333 | 0.415500 |
| [PyEnsmallen](fit_pyensmallen.py) | -27.3491110836 | 0.049111 | yes | 0.233333 | 0.268708 / 0.233333 / 0.229542 | 0.487583 |
| [Native C++](main.cpp) | -27.3491110836 | 0.049111 | yes | **0.044375** | 0.045750 / 0.043375 / 0.044375 | 0.165750 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[Public datasets](../../classics/prepare.R) · [R dependencies](../../classics/). See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
(cd classics && Rscript prepare.R)
.venv/bin/python tools/run.py cls-sdid21
```

The runner checks `private/inputs/cls-sdid21.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine cpp` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `ec8d21dee556a5537ad2da150d0ed4590a8af1497a38d4b453f4f79c83bf6522`
