# Causal Effects in Nonexperimental Studies: Reevaluating the Evaluation of Training Programs

Rajeev H. Dehejia; Sadek Wahba (1999) · [DOI: 10.1080/01621459.1999.10473858](https://doi.org/10.1080/01621459.1999.10473858)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#pub-dw99) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 2B, CPS-1, column (3), unadjusted quasi-difference

**NSW versus CPS-1** (`x0`) · Printed paper or manuscript: **-78** · absolute tolerance: **0.5**.

```text
1978 earnings ~ NSW treated + 1975 earnings
```

16,177 design rows from 16,177 source observations. Regressor columns: 3. Fixed-effect dimensions: 0.

causaldata::nsw_mixtape and Mixtape cps_mixtape.dta. Quasi-difference with an estimated lag coefficient (table note d), with 185 treated and 15,992 nonexperimental controls. The NSW data overlap with the 1986 and 2002 studies.

Source: JASA, Table 2, panel B, CPS-1 (3), p. 1056. https://users.nber.org/~rdehejia/papers/dehejia_wahba_jasa.pdf

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 7.46e-10.
The fastest median fit was Native Rust at 0.1447 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | -77.7051185383 | 0.29488 | yes | 0.574042 | 0.638125 / 0.574042 / 0.566333 | 1.379125 |
| [PyFixest](fit_pyfixest.py) | -77.7051185382 | 0.29488 | yes | 3.700041 | 3.966750 / 3.700041 / 3.595292 | 1.263459 |
| [Crabbymetrics](fit_crabbymetrics.py) | -77.7051185375 | 0.29488 | yes | 1.154625 | 1.206750 / 1.154625 / 1.132458 | 1.831375 |
| [Native Rust](main.rs) | -77.7051185382 | 0.29488 | yes | **0.144667** | 0.146875 / 0.144667 / 0.134666 | 5.122583 |
| [PyEnsmallen](fit_pyensmallen.py) | -77.7051185382 | 0.29488 | yes | 1.092375 | 1.127583 / 1.090625 / 1.092375 | 1.331750 |
| [Native C++](main.cpp) | -77.7051185382 | 0.29488 | yes | 2.409959 | 2.428125 / 2.409959 / 2.398750 | 2.470333 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[Public downloads](../../publicstudies/prepare.py) · Python, pandas, NumPy and curl. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
.venv/bin/python publicstudies/prepare.py
.venv/bin/python tools/run.py pub-dw99
```

The runner checks `private/inputs/pub-dw99.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `d4dce0a8b42b74fdd9a5a4249b8131fe82f997ba7f044cd4d35782b563f41512`
