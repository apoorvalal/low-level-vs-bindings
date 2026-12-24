# E-governance, Accountability, and Leakage in Public Programs: Experimental Evidence from a Financial Management Reform in India

Abhijit Banerjee; Esther Duflo; Clement Imbert; Santhosh Mathew; Rohini Pande (2020) · [DOI: 10.1257/app.20180302](https://doi.org/10.1257/app.20180302)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-97) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 8 · t8_pA_c1

**EFMS_Labour** (`x0`) · Indexed table value: **-770.4** · absolute tolerance: **0.05**.

```text
ExpLabour ~ EFMS_Labour | DistrictId + Year
```

4,253 design rows from 4,253 source observations. Regressor columns: 1. Fixed-effect dimensions: 2. Unit weights.

Source: DiD Replication Library, aeraej-97, Table 8 · t8_pA_c1; archived headline value.

Separate numerical reference: `-770.417051639173` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 7.84e-12.
The fastest median fit was Native Rust at 0.2418 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | -770.417051639 | 0.017052 | yes | 0.678916 | 0.638042 / 0.751500 / 0.678916 | 0.563250 |
| [PyFixest](fit_pyfixest.py) | -770.417051639 | 0.017052 | yes | 3.982250 | 4.011125 / 3.982250 / 3.969416 | 0.761417 |
| [Crabbymetrics](fit_crabbymetrics.py) | -770.417051639 | 0.017052 | yes | 1.216875 | 1.285541 / 1.216875 / 1.207000 | 0.527375 |
| [Native Rust](main.rs) | -770.417051639 | 0.017052 | yes | **0.241833** | 0.241833 / 0.233667 / 0.247709 | 1.253208 |
| [PyEnsmallen](fit_pyensmallen.py) | -770.417051639 | 0.017052 | yes | 0.629833 | 0.654708 / 0.629833 / 0.619750 | 0.787417 |
| [Native C++](main.cpp) | -770.417051639 | 0.017052 | yes | 0.316958 | 0.342750 / 0.316958 / 0.294083 | 0.552125 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 97
.venv/bin/python tools/run.py aeraej-97
```

The runner checks `private/inputs/aeraej-97.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `e0a2a3815196fc9844022b21c11432bdf37ca31f05435e216b31358b16f215d0`
