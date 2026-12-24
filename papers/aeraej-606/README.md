# Distributive Politics and Electoral Incentives: Evidence from Seven US State Legislatures

Toke S. Aidt; Julia Shvets (2012) · [DOI: 10.1257/pol.4.3.1](https://doi.org/10.1257/pol.4.3.1)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-606) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 5 col · headline

**tllastterm** (`x0`) · Printed paper or manuscript: **-14.4** · absolute tolerance: **0.05**.

```text
tottransfer ~ tllastterm | nameid + styearcat
```

8,166 design rows from 8,166 source observations. Regressor columns: 1. Fixed-effect dimensions: 2. Unit weights.

Source: Table 5, column 1, last term on total transfers per capita (1984 US dollars), legislator and state-year effects, N=8,166 (AEJ: Economic Policy, p. 20). https://www.juliashvets.com/s/AEJ-Aidt-Shvets.pdf#page=20

Separate numerical reference: `-14.4452173393491` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 3.73e-14.
The fastest median fit was Native Rust at 1.6872 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | -14.4452173394 | 0.045217 | yes | 12.117167 | 12.117167 / 12.119542 / 12.116667 | 0.780709 |
| [PyFixest](fit_pyfixest.py) | -14.4452173394 | 0.045217 | yes | 9.521959 | 9.673333 / 9.521959 / 9.405417 | 0.691416 |
| [Crabbymetrics](fit_crabbymetrics.py) | -14.4452173394 | 0.045217 | yes | 11.490292 | 11.625333 / 11.485334 / 11.490292 | 0.721458 |
| [Native Rust](main.rs) | -14.4452173394 | 0.045217 | yes | **1.687166** | 1.676292 / 1.698708 / 1.687166 | 2.278250 |
| [PyEnsmallen](fit_pyensmallen.py) | -14.4452173394 | 0.045217 | yes | 12.162083 | 12.081000 / 12.162083 / 12.270500 | 0.929125 |
| [Native C++](main.cpp) | -14.4452173394 | 0.045217 | yes | 6.007500 | 6.007500 / 6.025209 / 6.006208 | 1.067584 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 606
.venv/bin/python tools/run.py aeraej-606
```

The runner checks `private/inputs/aeraej-606.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `aaa657006ed29e575fcd48e2a5f9db99e5366a5fa8e5abb97669aeaf08d15429`
