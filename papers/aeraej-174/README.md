# Strike Three: Discrimination, Incentives, and Evaluation

Christopher A. Parsons; Johan Sulaeman; Michael C. Yates; Daniel S. Hamermesh (2011) · [DOI: 10.1257/aer.101.4.1410](https://doi.org/10.1257/aer.101.4.1410)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-174) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 4 · t4_c3

**pubxxq_upm** (`x0`) · Indexed table value: **-0.0107** · absolute tolerance: **5e-05**.

```text
pubxxcallstrike ~ pubxxupm + pubxxq_upm + pubxxscore + pubxxcd01 + pubxxcd02 + pubxxcd10 + pubxxcd11 + pubxxcd12 + pubxxcd20 + pubxxcd21 + pubxxcd22 + pubxxcd30 + pubxxcd31 + pubxxcd32 + pubxxid2 + pubxxid3 + pubxxid4 + pubxxid5 + pubxxid6 + pubxxid7 + pubxxid8 + pubxxid9 + pubxxtop
```

1,838,676 design rows from 1,838,676 source observations. Regressor columns: 24. Fixed-effect dimensions: 0. Unit weights.

Uses the archive’s preadjusted pitch-level columns. Upstream player and umpire adjustment is outside the timer.

Source: DiD Replication Library, aeraej-174, Table 4 · t4_c3; archived headline value.

Separate numerical reference: `-0.0106987592020405` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 1.98e-15.
The fastest median fit was Native Rust at 413.5667 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | -0.010698759202 | 1.2408e-06 | yes | 874.624584 | 1226.949167 / 862.970917 / 874.624584 | 196.913916 |
| [PyFixest](fit_pyfixest.py) | -0.010698759202 | 1.2408e-06 | yes | 906.997916 | 1103.089583 / 906.997916 / 525.645375 | 194.340833 |
| [Crabbymetrics](fit_crabbymetrics.py) | -0.010698759202 | 1.2408e-06 | yes | 7853.245958 | 7875.558417 / 7853.245958 / 7851.914334 | 191.812167 |
| [Native Rust](main.rs) | -0.010698759202 | 1.2408e-06 | yes | **413.566709** | 413.566709 / 420.727250 / 411.347375 | 1998.700084 |
| [PyEnsmallen](fit_pyensmallen.py) | -0.010698759202 | 1.2408e-06 | yes | 592.743750 | 592.402625 / 592.885709 / 592.743750 | 184.312250 |
| [Native C++](main.cpp) | -0.010698759202 | 1.2408e-06 | yes | 1703.782833 | 1736.078666 / 1703.782833 / 1701.446209 | 2908.190083 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 174
.venv/bin/python tools/run.py aeraej-174
```

The runner checks `private/inputs/aeraej-174.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `22b756e7958da779a948eaefb8a68833f685df56700f799e1340dfd305d8924b`
