# There Will Be Killing: Collectivization and Death of Draft Animals

Shuo Chen; Xiaohuan Lan (2017) · [DOI: 10.1257/app.20160247](https://doi.org/10.1257/app.20160247)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-104) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 2 · t2_c1

**treatment** (`x0`) · Printed paper or manuscript: **-0.045** · absolute tolerance: **0.0005**.

```text
ldraft ~ treatment | countycode + year
```

9,600 design rows from 9,600 source observations. Regressor columns: 1. Fixed-effect dimensions: 2. Unit weights.

Source: Chen and Lan, October 9, 2016 manuscript, p. 30, Table 2, column (1), collectivization, log draft animals, county and year effects, N = 9,600. https://ies.keio.ac.jp/upload/18-Xiaohuan-Lan.pdf

Separate numerical reference: `-0.0450649140394936` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 1.87e-16.
The fastest median fit was Native C++ at 0.3713 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | -0.0450649140395 | 6.4914e-05 | yes | 0.614167 | 0.648333 / 0.614167 / 0.608792 | 0.813750 |
| [PyFixest](fit_pyfixest.py) | -0.0450649140395 | 6.4914e-05 | yes | 5.018333 | 5.127417 / 5.018333 / 4.859375 | 0.870625 |
| [Crabbymetrics](fit_crabbymetrics.py) | -0.0450649140395 | 6.4914e-05 | yes | 2.606292 | 2.618709 / 2.566000 / 2.606292 | 0.899584 |
| [Native Rust](main.rs) | -0.0450649140395 | 6.4914e-05 | yes | 0.482208 | 0.482208 / 0.490958 / 0.475167 | 2.974959 |
| [PyEnsmallen](fit_pyensmallen.py) | -0.0450649140395 | 6.4914e-05 | yes | 0.712083 | 0.754792 / 0.712083 / 0.708167 | 0.775334 |
| [Native C++](main.cpp) | -0.0450649140395 | 6.4914e-05 | yes | **0.371292** | 0.376042 / 0.371292 / 0.348666 | 1.321541 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 104
.venv/bin/python tools/run.py aeraej-104
```

The runner checks `private/inputs/aeraej-104.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine cpp` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `da18cfa12231463363561394750e4e0c7b9985a273cd05c846a65f66629de53b`
