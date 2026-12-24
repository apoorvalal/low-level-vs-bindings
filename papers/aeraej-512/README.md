# Estimating Social Preferences and Gift Exchange at Work

Stefano DellaVigna; John A. List; Ulrike Malmendier; Gautam Rao (2022) · [DOI: 10.1257/aer.20190920](https://doi.org/10.1257/aer.20190920)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-512) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 1, Productivity Experiment (Experiment 1), col · headline

**d_pos_gift** (`x0`) · Printed paper or manuscript: **0.603** · absolute tolerance: **0.0005**.

```text
output ~ d_pos_gift + d_neg_gift + d_knd_gift + output58mean
```

892 design rows from 892 source observations. Regressor columns: 5. Fixed-effect dimensions: 0. Unit weights.

Source: Table 1, column 3, positive monetary gift on envelope output in batches 9–10, controlling for batches 5–8; N=892 (DellaVigna’s August 2021 manuscript). https://sdellavi.com/pdf/SocialPreferencesWorkAug27.pdf#page=37

Separate numerical reference: `0.602861458195985` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 2.87e-13.
The fastest median fit was Native Rust at 0.0129 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 0.602861458196 | 0.00013854 | yes | 0.218291 | 0.243625 / 0.218291 / 0.210625 | 0.402917 |
| [PyFixest](fit_pyfixest.py) | 0.602861458196 | 0.00013854 | yes | 2.514792 | 2.678167 / 2.453125 / 2.514792 | 0.594584 |
| [Crabbymetrics](fit_crabbymetrics.py) | 0.602861458196 | 0.00013854 | yes | 0.198625 | 0.216375 / 0.198625 / 0.187625 | 0.399250 |
| [Native Rust](main.rs) | 0.602861458196 | 0.00013854 | yes | **0.012875** | 0.018375 / 0.012875 / 0.012042 | 0.305292 |
| [PyEnsmallen](fit_pyensmallen.py) | 0.602861458196 | 0.00013854 | yes | 0.225042 | 0.248209 / 0.225042 / 0.218333 | 0.616375 |
| [Native C++](main.cpp) | 0.602861458196 | 0.00013854 | yes | 0.030750 | 0.035333 / 0.030750 / 0.030083 | 0.148750 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 512
.venv/bin/python tools/run.py aeraej-512
```

The runner checks `private/inputs/aeraej-512.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `dade375311d2c573c60b7cf89b13ac40a31fb2d5bb77762ca7e8860e6cb02a42`
