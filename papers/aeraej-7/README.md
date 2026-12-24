# Wall Street and the Housing Bubble

Ing-Haw Cheng; Sahil Raina; Wei Xiong (2014) · [DOI: 10.1257/aer.104.9.2797](https://doi.org/10.1257/aer.104.9.2797)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-7) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 9 · t9_did_0v1

**treatment:post** (`x0`) · Printed paper or manuscript: **0.093** · absolute tolerance: **0.0005**.

```text
vti ~ treatment * post
```

243 design rows from 243 source observations. Regressor columns: 4. Fixed-effect dimensions: 0. Unit weights.

Source: Table 9, row 2, value-to-income DiD: securitization agents versus equity analysts, N=243 (AER, p. 2826). https://wxiong.mycpanel.princeton.edu/papers/WallStreet.pdf#page=30

Separate numerical reference: `0.0927341382804394` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 1.77e-14.
The fastest median fit was Native Rust at 0.0032 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 0.0927341382804 | 0.00026586 | yes | 0.167250 | 0.184291 / 0.162334 / 0.167250 | 0.366583 |
| [PyFixest](fit_pyfixest.py) | 0.0927341382804 | 0.00026586 | yes | 2.466875 | 2.523417 / 2.466875 / 2.394708 | 0.391875 |
| [Crabbymetrics](fit_crabbymetrics.py) | 0.0927341382804 | 0.00026586 | yes | 0.132916 | 0.147875 / 0.132916 / 0.127792 | 0.589000 |
| [Native Rust](main.rs) | 0.0927341382804 | 0.00026586 | yes | **0.003250** | 0.004416 / 0.003250 / 0.003083 | 0.126875 |
| [PyEnsmallen](fit_pyensmallen.py) | 0.0927341382804 | 0.00026586 | yes | 0.162167 | 0.201500 / 0.162167 / 0.152750 | 0.411792 |
| [Native C++](main.cpp) | 0.0927341382804 | 0.00026586 | yes | 0.007292 | 0.009875 / 0.007292 / 0.006959 | 0.063417 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 7
.venv/bin/python tools/run.py aeraej-7
```

The runner checks `private/inputs/aeraej-7.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `1cb9209300f26fc320ee015846713015d4513e7a72ef52694a0f21950b2ca342`
