# The Rise of Fiscal Capacity: Administration and State Consolidation in the Holy Roman Empire

Cantoni et al. (2024) · [DOI: 10.3982/ECTA20612](https://doi.org/10.3982/ECTA20612)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#hull-18) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## S18-P012 · FISCAL-T8-C1-MARRIAGE-RULERS

**fiscal reform** (`x0`) · Printed paper or manuscript: **0.289** · absolute tolerance: **0.0005**.

```text
Log gains in connected rulers through daughters’ marriages ~ reform | polity + year
```

4,296 design rows from 4,296 source observations. Regressor columns: 1. Fixed-effect dimensions: 2.

Source: Analogue of equation (4); main-text Table VIII, column (1); Hull archive S18-P012

Separate numerical reference: `0.2886901715560247` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 8.88e-16.
The fastest median fit was Native Rust at 0.4269 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 0.28869017125 | 0.00030983 | yes | 2.795708 | 2.795708 / 2.791000 / 2.830542 | 0.506750 |
| [PyFixest](fit_pyfixest.py) | 0.28869017125 | 0.00030983 | yes | 4.981250 | 4.981250 / 4.909292 / 5.204334 | 0.727250 |
| [Crabbymetrics](fit_crabbymetrics.py) | 0.28869017125 | 0.00030983 | yes | 3.884375 | 3.915292 / 3.884375 / 3.825708 | 0.521125 |
| [Native Rust](main.rs) | 0.28869017125 | 0.00030983 | yes | **0.426917** | 0.431250 / 0.426917 / 0.416833 | 1.172542 |
| [PyEnsmallen](fit_pyensmallen.py) | 0.28869017125 | 0.00030983 | yes | 2.792833 | 2.799875 / 2.792833 / 2.792791 | 0.780209 |
| [Native C++](main.cpp) | 0.28869017125 | 0.00030983 | yes | 1.476333 | 1.532500 / 1.468208 / 1.476333 | 0.516375 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[Hull extractor](../../hull/extract.py) · requires the [original archive and prepared tables](../../hull/). See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
../.venv/bin/python hull/extract.py
.venv/bin/python tools/run.py hull-18
```

The runner checks `private/inputs/hull-18.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `cdd372ec1f08dd27ea422ec0d70bbc27039829eaa1fda4040b4da9b5370bf72d`
