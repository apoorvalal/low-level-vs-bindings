# Investment Banks as Corporate Monitors in the Early Twentieth Century United States

Carola Frydman; Eric Hilt (2017) · [DOI: 10.1257/aer.20150143](https://doi.org/10.1257/aer.20150143)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-13) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 4, col. 1

**pctundw13post20** (`x0`) · Printed paper or manuscript: **-0.044** · absolute tolerance: **0.0005**.

```text
q ~ pctundw13post20 + pctundw13trend + lLassets + surplus3 | RRid + year
```

1,084 design rows from 1,084 source observations. Regressor columns: 4. Fixed-effect dimensions: 2. Unit weights.

The saved data also support a binary event study. Here the target is continuous pre-period underwriting exposure interacted with the post period.

Source: Table 4, col. 1 (Tobin’s Q). Table transcription in the source audit, lines 72–75; model at lines 115–120.

Separate numerical reference: `-0.0436986259661189` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 9.23e-16.
The fastest median fit was Native Rust at 0.1775 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | -0.0436986259661 | 0.00030137 | yes | 1.082667 | 1.159542 / 1.052084 / 1.082667 | 0.831750 |
| [PyFixest](fit_pyfixest.py) | -0.0436986259661 | 0.00030137 | yes | 4.020916 | 3.989042 / 4.020916 / 4.069000 | 0.441542 |
| [Crabbymetrics](fit_crabbymetrics.py) | -0.0436986259661 | 0.00030137 | yes | 1.898042 | 1.934750 / 1.898042 / 1.889916 | 0.475084 |
| [Native Rust](main.rs) | -0.0436986259661 | 0.00030137 | yes | **0.177500** | 0.186250 / 0.177500 / 0.174792 | 0.467458 |
| [PyEnsmallen](fit_pyensmallen.py) | -0.0436986259661 | 0.00030137 | yes | 0.975958 | 0.990584 / 0.975958 / 0.965833 | 0.443333 |
| [Native C++](main.cpp) | -0.0436986259661 | 0.00030137 | yes | 0.378542 | 0.405250 / 0.378542 / 0.353167 | 0.313917 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 13
.venv/bin/python tools/run.py aeraej-13
```

The runner checks `private/inputs/aeraej-13.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `62f4edd34cebfb0320c877be7ec85c8e9bbd28db28679b8c02c3a06619f73686`
