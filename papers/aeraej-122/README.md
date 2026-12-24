# How Merchant Towns Shaped Parliaments: From the Norman Conquest of England to the Great Reform Act

Charles Angelucci; Simone Meraglia; Nico Voigtländer (2022) · [DOI: 10.1257/aer.20200885](https://doi.org/10.1257/aer.20200885)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-122) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 2 · t2_c1

**grant_farm_1348** (`x0`) · Indexed table value: **0.439** · absolute tolerance: **0.0005**.

```text
Parliament_1348 ~ grant_farm_1348 + royal_borough
```

549 design rows from 549 source observations. Regressor columns: 3. Fixed-effect dimensions: 0. Unit weights.

Source: DiD Replication Library, aeraej-122, Table 2 · t2_c1; archived headline value.

Separate numerical reference: `0.438717155774553` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 1.68e-14.
The fastest median fit was Native Rust at 0.0045 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 0.438717155775 | 0.00028284 | yes | 0.182208 | 0.200041 / 0.182208 / 0.172334 | 0.551459 |
| [PyFixest](fit_pyfixest.py) | 0.438717155775 | 0.00028284 | yes | 2.230125 | 2.342459 / 2.230125 / 2.221125 | 0.367709 |
| [Crabbymetrics](fit_crabbymetrics.py) | 0.438717155775 | 0.00028284 | yes | 0.142792 | 0.158375 / 0.142792 / 0.136292 | 0.573333 |
| [Native Rust](main.rs) | 0.438717155775 | 0.00028284 | yes | **0.004458** | 0.006125 / 0.004458 / 0.004208 | 0.173250 |
| [PyEnsmallen](fit_pyensmallen.py) | 0.438717155775 | 0.00028284 | yes | 0.180042 | 0.200917 / 0.175833 / 0.180042 | 0.587875 |
| [Native C++](main.cpp) | 0.438717155775 | 0.00028284 | yes | 0.010791 | 0.015583 / 0.010791 / 0.010291 | 0.071458 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 122
.venv/bin/python tools/run.py aeraej-122
```

The runner checks `private/inputs/aeraej-122.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `36f22822b2586b7bd46a403fab6809f8aa5d20a643b6f6db8398e6b5fe375368`
