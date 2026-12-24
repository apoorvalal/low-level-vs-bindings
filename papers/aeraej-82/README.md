# Incentive Schemes for Local Government: Theory and Evidence from Comprehensive Performance Assessment in England

Ben Lockwood; Francesco Porcelli (2013) · [DOI: 10.1257/pol.5.3.254](https://doi.org/10.1257/pol.5.3.254)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-82) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 2 · t2_cA

**dummyCPAengland** (`x0`) · Indexed table value: **3.67** · absolute tolerance: **0.005**.

```text
aggout ~ dummyCPAengland + lgrantrp + CONdummy + LDdummy + OTHERdummy + NOCdummy + bythirds + lgdhir + ljobseek + lage_0_16 + lage_over65 + lvatfinancial + ldisability + ltaxbasep + lpopdens + lreligious + lwhite + lhighqualified + ltenure + lselfemployed + lgrantrpavg + LABdummyavg + CONdummyavg + LDdummyavg + OTHERdummyavg + NOCdummyavg + lgdhiravg + ljobseekavg + lage_0_16avg + lage_over65avg + lvatfinancialavg + ltaxbasepavg + lpopdensavg + ldisabilityavg | code + year
```

1,397 design rows from 1,397 source observations. Regressor columns: 14. Fixed-effect dimensions: 2. Unit weights.

Source: DiD Replication Library, aeraej-82, Table 2 · t2_cA; archived headline value.

Separate numerical reference: `3.67370515124068` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 3.15e-14.
The fastest median fit was Native Rust at 0.7758 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 3.67370515124 | 0.0037052 | yes | 2.962583 | 3.943250 / 2.673875 / 2.962583 | 0.863541 |
| [PyFixest](fit_pyfixest.py) | 3.67370515124 | 0.0037052 | yes | 5.833459 | 5.899333 / 5.833459 / 5.675834 | 0.952792 |
| [Crabbymetrics](fit_crabbymetrics.py) | 3.67370515124 | 0.0037052 | yes | 4.770458 | 4.737042 / 4.772458 / 4.770458 | 1.037875 |
| [Native Rust](main.rs) | 3.67370515124 | 0.0037052 | yes | **0.775792** | 0.773625 / 0.781375 / 0.775792 | 0.915333 |
| [PyEnsmallen](fit_pyensmallen.py) | 3.67370515124 | 0.0037052 | yes | 2.241042 | 2.321000 / 2.241042 / 2.238500 | 0.725417 |
| [Native C++](main.cpp) | 3.67370515124 | 0.0037052 | yes | 0.978250 | 0.988042 / 0.978250 / 0.969000 | 0.969042 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 82
.venv/bin/python tools/run.py aeraej-82
```

The runner checks `private/inputs/aeraej-82.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `c3dea1dbbdc9c090534d286e897a262d038b352847f67b6328911d1452a4d1fe`
