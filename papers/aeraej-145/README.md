# Public Information Is an Incentive for Politicians: Experimental Evidence from Delhi Elections

Abhijit Banerjee; Nils Enevoldsen; Rohini Pande; Michael Walton (2024) · [DOI: 10.1257/app.20220088](https://doi.org/10.1257/app.20220088)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-145) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 5 · t5_c2

**post::1:treatmentmcd_rd2** (`x0`) · Indexed table value: **-0.048** · absolute tolerance: **0.0005**.

```text
toilet_index ~ post + i(post, treatmentmcd_rd2, ref = 0) | ward_rd2
```

932 design rows from 932 source observations. Regressor columns: 2. Fixed-effect dimensions: 1. Unit weights.

Source: DiD Replication Library, aeraej-145, Table 5 · t5_c2; archived headline value.

Separate numerical reference: `-0.0480322218146524` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 3.54e-16.
The fastest median fit was Native C++ at 0.0254 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | -0.0480322218147 | 3.2222e-05 | yes | 0.210292 | 0.241792 / 0.210292 / 0.201083 | 0.614750 |
| [PyFixest](fit_pyfixest.py) | -0.0480322218147 | 3.2222e-05 | yes | 3.443209 | 3.490125 / 3.443209 / 3.375833 | 0.404208 |
| [Crabbymetrics](fit_crabbymetrics.py) | -0.0480322218147 | 3.2222e-05 | yes | 0.396791 | 0.421750 / 0.396791 / 0.382208 | 0.427000 |
| [Native Rust](main.rs) | -0.0480322218147 | 3.2222e-05 | yes | 0.062583 | 0.069041 / 0.062583 / 0.050625 | 0.306333 |
| [PyEnsmallen](fit_pyensmallen.py) | -0.0480322218147 | 3.2222e-05 | yes | 0.214333 | 0.237417 / 0.214333 / 0.199500 | 0.641041 |
| [Native C++](main.cpp) | -0.0480322218147 | 3.2222e-05 | yes | **0.025416** | 0.028666 / 0.025333 / 0.025416 | 0.142250 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 145
.venv/bin/python tools/run.py aeraej-145
```

The runner checks `private/inputs/aeraej-145.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine cpp` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `e5962e1dda426c69c01ac436efe63d6386eac117a9a3d677cf3171dbe64bf5a6`
