# Coase and Cap-and-Trade: Evidence on the Independence Property from the European Carbon Market

Aleksandar Zaklan (2023) · [DOI: 10.1257/pol.20210028](https://doi.org/10.1257/pol.20210028)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-38) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 3 · t3_c1

**interact_post_treatment_treated** (`x0`) · Indexed table value: **-0.095** · absolute tolerance: **0.0005**.

```text
ln_emissions ~ post_treatment + treated + interact_post_treatment_treated + i(year) | firm_num
```

3,465 design rows from 3,465 source observations. Regressor columns: 9. Fixed-effect dimensions: 1. Unit weights.

The post indicator equals the sum of the 2013–17 year dummies. The interaction remains in the regression; the redundant main effect is omitted.

Source: DiD Replication Library, aeraej-38, Table 3 · t3_c1; archived headline value.

Separate numerical reference: `-0.0953424288689779` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 3.05e-14.
The fastest median fit was Native C++ at 0.3789 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | -0.095342428869 | 0.00034243 | yes | 0.715459 | 0.755417 / 0.704209 / 0.715459 | 0.659000 |
| [PyFixest](fit_pyfixest.py) | -0.0953424288689 | 0.00034243 | yes | 4.604541 | 4.631625 / 4.542000 / 4.604541 | 0.952667 |
| [Crabbymetrics](fit_crabbymetrics.py) | -0.095342428869 | 0.00034243 | yes | 1.645458 | 1.702917 / 1.645458 / 1.628792 | 0.664458 |
| [Native Rust](main.rs) | -0.095342428869 | 0.00034243 | yes | 0.535292 | 0.533833 / 0.547416 / 0.535292 | 1.373583 |
| [PyEnsmallen](fit_pyensmallen.py) | -0.095342428869 | 0.00034243 | yes | 0.640958 | 0.672333 / 0.640958 / 0.629000 | 0.970292 |
| [Native C++](main.cpp) | -0.095342428869 | 0.00034243 | yes | **0.378917** | 0.378917 / 0.382167 / 0.357833 | 0.915958 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 38
.venv/bin/python tools/run.py aeraej-38
```

The runner checks `private/inputs/aeraej-38.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine cpp` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `3255ccc15f95b49864e3a408e9fc959df77f63c2791a9e12204c9ac6d1c5cd04`
