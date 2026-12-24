# The War on Poverty's Experiment in Public Medicine: Community Health Centers and the Mortality of Older Americans

Martha J. Bailey; Andrew Goodman-Bacon (2015) · [DOI: 10.1257/aer.20120070](https://doi.org/10.1257/aer.20120070)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-231) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 2, Panel A · t2a_c2_y5to9

**did1::5** (`x0`) · Indexed table value: **-18.885** · absolute tolerance: **0.0005**.

```text
amr ~ i(did1, ref = -1) + D_pct59inclt3k_t + D_60pctnonwhit_t + D_60pctrurf_t + D_60pcturban_t + D_tot_act_md_t + R_tranpcret + R_tranpcpa1 + H_bpc + H_hpc | fips + year^Durb + year^stfips
```

91,320 design rows from 91,320 source observations. Regressor columns: 15. Fixed-effect dimensions: 3. Uses nonuniform weights.

Source: DiD Replication Library, aeraej-231, Table 2, Panel A · t2a_c2_y5to9; archived headline value.

Separate numerical reference: `-18.8848711310916` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 1.02e-12.
The fastest median fit was Native Rust at 66.9577 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | -18.8848711311 | 0.00012887 | yes | 237.553958 | 237.553958 / 235.877250 / 247.780584 | 8.430791 |
| [PyFixest](fit_pyfixest.py) | -18.8848711311 | 0.00012887 | yes | 154.497458 | 154.497458 / 155.309375 / 153.498584 | 12.884125 |
| [Crabbymetrics](fit_crabbymetrics.py) | -18.8848711311 | 0.00012887 | yes | 12632.353166 | 13049.081250 / 12632.353166 / 11953.936583 | 13.008667 |
| [Native Rust](main.rs) | -18.8848711311 | 0.00012887 | yes | **66.957750** | 66.957750 / 67.088750 / 66.687000 | 61.371541 |
| [PyEnsmallen](fit_pyensmallen.py) | -18.8848711311 | 0.00012887 | yes | 230.047542 | 241.299042 / 230.047542 / 222.353875 | 12.002792 |
| [Native C++](main.cpp) | -18.8848711311 | 0.00012887 | yes | 134.762500 | 134.769333 / 134.667500 / 134.762500 | 59.842625 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 231
.venv/bin/python tools/run.py aeraej-231
```

The runner checks `private/inputs/aeraej-231.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `9e7f15d76a771ec10bb3adb69f252b33198f9d0ba977deb1d073158d666b12b9`
