# Property Rights and Gender Bias: Evidence from Land Reform in West Bengal

Sonia Bhalotra; Abhishek Chakravarty; Dilip Mookherjee; Francisco J. Pino (2019) · [DOI: 10.1257/app.20160262](https://doi.org/10.1257/app.20160262)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-366) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 9 · t9_c6

**LR::1:firstson** (`x0`) · Indexed table value: **-0.049** · absolute tolerance: **0.0005**.

```text
boy ~ agrland + i(LR) + i(firstson) + i(LR, firstson, ref = 0) + ceiling + pattalandcum | hhid + year
```

24,696 design rows from 24,696 source observations. Regressor columns: 6. Fixed-effect dimensions: 2. Unit weights.

Source: DiD Replication Library, aeraej-366, Table 9 · t9_c6; archived headline value.

Separate numerical reference: `-0.0486336454849976` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 3.05e-15.
The fastest median fit was Native Rust at 7.3332 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | -0.0486336454857 | 0.00036635 | yes | 24.702250 | 24.782042 / 24.702250 / 24.568583 | 2.971708 |
| [PyFixest](fit_pyfixest.py) | -0.0486336454857 | 0.00036635 | yes | 20.273750 | 20.440125 / 20.273750 / 20.198583 | 2.479500 |
| [Crabbymetrics](fit_crabbymetrics.py) | -0.0486336454857 | 0.00036635 | yes | 197.878708 | 212.444917 / 197.878708 / 194.307000 | 2.569166 |
| [Native Rust](main.rs) | -0.0486336454857 | 0.00036635 | yes | **7.333209** | 7.333209 / 7.340667 / 7.188750 | 9.451875 |
| [PyEnsmallen](fit_pyensmallen.py) | -0.0486336454857 | 0.00036635 | yes | 23.952250 | 23.979792 / 23.950833 / 23.952250 | 2.913500 |
| [Native C++](main.cpp) | -0.0486336454857 | 0.00036635 | yes | 14.122750 | 14.122750 / 14.094208 / 14.190625 | 5.738958 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 366
.venv/bin/python tools/run.py aeraej-366
```

The runner checks `private/inputs/aeraej-366.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `147e6f79edea0d8c7cc422ea41b27815c9400f8f7065b2b142be93a826b242ef`
