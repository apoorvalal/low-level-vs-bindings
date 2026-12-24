# Minimum Wages and Employment: A Case Study of the Fast-Food Industry in New Jersey and Pennsylvania

David Card; Alan B. Krueger (1994)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#pub-ck94) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 4, model (i), row 1

**New Jersey** (`x0`) · Printed paper or manuscript: **2.33** · absolute tolerance: **0.005**.

```text
Δ FTE employment ~ New Jersey
```

357 design rows from 357 source observations. Regressor columns: 2. Fixed-effect dimensions: 0.

Card’s njmin.zip, public.dat and check.sas. FTE includes managers and half of part-time workers. Both wages required unless permanently closed.

Source: AER 84, p. 780, Table 4(i). https://davidcard.berkeley.edu/papers/njmin-aer.pdf

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 1.42e-14.
The fastest median fit was Native Rust at 0.0030 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 2.32583118888 | 0.0041688 | yes | 0.179375 | 0.206334 / 0.179375 / 0.166375 | 0.392541 |
| [PyFixest](fit_pyfixest.py) | 2.32583118888 | 0.0041688 | yes | 2.422125 | 2.698042 / 2.422125 / 2.387916 | 0.601000 |
| [Crabbymetrics](fit_crabbymetrics.py) | 2.32583118888 | 0.0041688 | yes | 0.145584 | 0.193625 / 0.145584 / 0.127292 | 0.640250 |
| [Native Rust](main.rs) | 2.32583118888 | 0.0041688 | yes | **0.003042** | 0.005625 / 0.003042 / 0.002500 | 0.135292 |
| [PyEnsmallen](fit_pyensmallen.py) | 2.32583118888 | 0.0041688 | yes | 0.156417 | 0.181500 / 0.156417 / 0.147250 | 0.447292 |
| [Native C++](main.cpp) | 2.32583118888 | 0.0041688 | yes | 0.006709 | 0.010167 / 0.006709 / 0.006292 | 0.061083 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[Public downloads](../../publicstudies/prepare.py) · Python, pandas, NumPy and curl. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
.venv/bin/python publicstudies/prepare.py
.venv/bin/python tools/run.py pub-ck94
```

The runner checks `private/inputs/pub-ck94.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `9cfdae4fc2afcce76fa741c5dc8d17fb3142aee75c8e74b135699aaa03facaf5`
