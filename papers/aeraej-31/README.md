# Corruption Dynamics: The Golden Goose Effect

Paul Niehaus; Sandip Sukhtankar (2013) · [DOI: 10.1257/pol.5.4.230](https://doi.org/10.1257/pol.5.4.230)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-31) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 4 (did.tex) · t4_c2

**or_orshock** (`x0`) · Indexed table value: **-87.9** · absolute tolerance: **0.05**.

```text
rateproff ~ orshock + or_orshock + apshock1 + ap_apshock1 + apshock2 + ap_apshock2 + day + ratepr + holiday + season1 + season2 + dayofmonth + dayofmonth2 + dayofmonth3 | did
```

16,470 design rows from 16,470 source observations. Regressor columns: 14. Fixed-effect dimensions: 1. Unit weights.

Source: DiD Replication Library, aeraej-31, Table 4 (did.tex) · t4_c2; archived headline value.

Separate numerical reference: `-87.9022823793854` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 2.97e-11.
The fastest median fit was Native C++ at 3.0372 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | -87.9022823793 | 0.0022824 | yes | 3.767916 | 3.835375 / 3.767916 / 3.744291 | 2.760000 |
| [PyFixest](fit_pyfixest.py) | -87.9022823793 | 0.0022824 | yes | 9.571375 | 9.773958 / 9.571375 / 9.558916 | 3.157250 |
| [Crabbymetrics](fit_crabbymetrics.py) | -87.9022823793 | 0.0022824 | yes | 22.532958 | 21.159458 / 22.646583 / 22.532958 | 2.793000 |
| [Native Rust](main.rs) | -87.9022823793 | 0.0022824 | yes | 3.701792 | 3.697416 / 3.706542 / 3.701792 | 8.324042 |
| [PyEnsmallen](fit_pyensmallen.py) | -87.9022823793 | 0.0022824 | yes | 3.100583 | 3.148667 / 3.100583 / 3.050500 | 3.220916 |
| [Native C++](main.cpp) | -87.9022823793 | 0.0022824 | yes | **3.037166** | 3.082750 / 3.036625 / 3.037166 | 6.677000 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 31
.venv/bin/python tools/run.py aeraej-31
```

The runner checks `private/inputs/aeraej-31.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine cpp` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `0f43ba7dd77240512eccfb7ebcf24f23675bff7a62ce094bd8fc5dddd34e5d93`
