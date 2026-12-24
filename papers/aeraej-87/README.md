# Increasing Organ Donor Registration as a Means to Increase Transplantation: An Experiment with Actual Organ Donor Registrations

Judd B. Kessler; Alvin E. Roth (2025) · [DOI: 10.1257/pol.20220760](https://doi.org/10.1257/pol.20220760)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-87) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 3 · t3_c2

**posttreat** (`x0`) · Indexed table value: **-0.0194** · absolute tolerance: **5e-05**.

```text
PercentDonor ~ treat + post + posttreat | state_num + yq
```

820 design rows from 820 source observations. Regressor columns: 1. Fixed-effect dimensions: 2. Unit weights.

Source: DiD Replication Library, aeraej-87, Table 3 · t3_c2; archived headline value.

Separate numerical reference: `-0.0194378119153817` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 4.86e-17.
The fastest median fit was Native Rust at 0.0612 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | -0.0194378119154 | 3.7812e-05 | yes | 0.447084 | 0.483208 / 0.447084 / 0.439666 | 0.575416 |
| [PyFixest](fit_pyfixest.py) | -0.0194378119154 | 3.7812e-05 | yes | 3.432583 | 3.432583 / 3.376375 / 3.444500 | 0.615667 |
| [Crabbymetrics](fit_crabbymetrics.py) | -0.0194378119154 | 3.7812e-05 | yes | 0.624375 | 0.649542 / 0.624375 / 0.594375 | 0.415209 |
| [Native Rust](main.rs) | -0.0194378119154 | 3.7812e-05 | yes | **0.061250** | 0.074833 / 0.061250 / 0.058833 | 0.265750 |
| [PyEnsmallen](fit_pyensmallen.py) | -0.0194378119154 | 3.7812e-05 | yes | 0.451291 | 0.470167 / 0.451291 / 0.442709 | 0.388250 |
| [Native C++](main.cpp) | -0.0194378119154 | 3.7812e-05 | yes | 0.131250 | 0.144709 / 0.131250 / 0.121833 | 0.134291 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 87
.venv/bin/python tools/run.py aeraej-87
```

The runner checks `private/inputs/aeraej-87.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `3862418f233b1f2c57da33e08448ca3153b9742eea9c11d2e312b6f83d1e1a99`
