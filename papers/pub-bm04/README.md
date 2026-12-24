# Are Emily and Greg More Employable Than Lakisha and Jamal? A Field Experiment on Labor Market Discrimination

Marianne Bertrand; Sendhil Mullainathan (2004) · [DOI: 10.1257/0002828042002561](https://doi.org/10.1257/0002828042002561)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#pub-bm04) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 1, all sent résumés, difference in callback rates

**White-sounding name** (`x0`) · Printed paper or manuscript: **3.20** · absolute tolerance: **0.005**.

```text
100 × callback ~ White-sounding name
```

4,870 design rows from 4,870 source observations. Regressor columns: 2. Fixed-effect dimensions: 0.

AER::ResumeNames. A binary-treatment slope is the difference of means, in percentage points.

Source: Table 1, all résumés. https://www.povertyactionlab.org/sites/default/files/research-paper/3%20A%20Field%20Experiment%20on%20Labor%20Market%20Discrimination%20Sep%2004.pdf

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 1.17e-12.
The fastest median fit was Native Rust at 0.0265 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 3.20328542094 | 0.0032854 | yes | 0.269541 | 0.300958 / 0.268500 / 0.269541 | 0.435000 |
| [PyFixest](fit_pyfixest.py) | 3.20328542094 | 0.0032854 | yes | 2.780875 | 3.030625 / 2.780875 / 2.709084 | 0.436333 |
| [Crabbymetrics](fit_crabbymetrics.py) | 3.20328542094 | 0.0032854 | yes | 0.362959 | 0.382250 / 0.362959 / 0.345125 | 0.478125 |
| [Native Rust](main.rs) | 3.20328542094 | 0.0032854 | yes | **0.026542** | 0.027125 / 0.026542 / 0.026542 | 1.135042 |
| [PyEnsmallen](fit_pyensmallen.py) | 3.20328542094 | 0.0032854 | yes | 0.396125 | 0.462500 / 0.396125 / 0.387833 | 0.931833 |
| [Native C++](main.cpp) | 3.20328542094 | 0.0032854 | yes | 0.080959 | 0.090333 / 0.080959 / 0.080375 | 0.372083 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[Public downloads](../../publicstudies/prepare.py) · Python, pandas, NumPy and curl. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
.venv/bin/python publicstudies/prepare.py
.venv/bin/python tools/run.py pub-bm04
```

The runner checks `private/inputs/pub-bm04.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `de22803bacb0b017a102f375de7b14e56a04d8de260ded7f36f4da3c87021ee2`
