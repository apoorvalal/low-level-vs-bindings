# When Does Product Liability Risk Chill Innovation? Evidence from Medical Implants

Alberto Galasso; Hong Luo (2022) · [DOI: 10.1257/pol.20190757](https://doi.org/10.1257/pol.20190757)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-39) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 2 · t2_c1

**implantXafter1990** (`x0`) · Indexed table value: **-0.533** · absolute tolerance: **0.0005**.

```text
patents ~ implantXafter1990 | id + year
```

29,733 design rows from 29,733 source observations. Regressor columns: 1. Fixed-effect dimensions: 2. Unit weights.

Source: DiD Replication Library, aeraej-39, Table 2 · t2_c1; archived headline value.

Separate numerical reference: `-0.532841711300866` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 8.33e-15.
The fastest median fit was Native C++ at 0.9752 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | -0.532841711301 | 0.00015829 | yes | 1.092167 | 1.108291 / 1.092167 / 1.073584 | 1.237417 |
| [PyFixest](fit_pyfixest.py) | -0.532841711301 | 0.00015829 | yes | 6.218209 | 6.326250 / 6.218209 / 6.084042 | 1.307834 |
| [Crabbymetrics](fit_crabbymetrics.py) | -0.532841711301 | 0.00015829 | yes | 8.439542 | 8.439542 / 8.681750 / 8.386083 | 1.519542 |
| [Native Rust](main.rs) | -0.532841711301 | 0.00015829 | yes | 1.217292 | 1.217292 / 1.212417 / 1.232083 | 6.995875 |
| [PyEnsmallen](fit_pyensmallen.py) | -0.532841711301 | 0.00015829 | yes | 1.258417 | 1.269167 / 1.258417 / 1.237333 | 1.584125 |
| [Native C++](main.cpp) | -0.532841711301 | 0.00015829 | yes | **0.975166** | 0.967042 / 0.975166 / 0.979500 | 2.723833 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 39
.venv/bin/python tools/run.py aeraej-39
```

The runner checks `private/inputs/aeraej-39.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine cpp` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `e05b427714e6ca5db65c4cbea1da6819fbe8292b6302095da5f67612aaf42bfe`
