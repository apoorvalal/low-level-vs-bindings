# Stimulating the Vote: ARRA Road Spending and Vote Share

Emiliano Huet-Vaughn (2019) · [DOI: 10.1257/pol.20170151](https://doi.org/10.1257/pol.20170151)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-34) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 2 · t2_c1

**treat_2012e** (`x0`) · Indexed table value: **1.6537** · absolute tolerance: **5e-05**.

```text
demo_share ~ treated + treat_2012e + i(T)
```

2,260 design rows from 2,260 source observations. Regressor columns: 6. Fixed-effect dimensions: 0. Unit weights.

Source: DiD Replication Library, aeraej-34, Table 2 · t2_c1; archived headline value.

Separate numerical reference: `1.65373206781502` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 2.4e-13.
The fastest median fit was Native Rust at 0.0352 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 1.65373206781 | 3.2068e-05 | yes | 0.345125 | 0.357250 / 0.327209 / 0.345125 | 0.505917 |
| [PyFixest](fit_pyfixest.py) | 1.65373206782 | 3.2068e-05 | yes | 2.812417 | 2.902875 / 2.812417 / 2.775166 | 0.483041 |
| [Crabbymetrics](fit_crabbymetrics.py) | 1.65373206781 | 3.2068e-05 | yes | 0.400625 | 0.421167 / 0.400625 / 0.363791 | 0.833084 |
| [Native Rust](main.rs) | 1.65373206782 | 3.2068e-05 | yes | **0.035208** | 0.036709 / 0.035208 / 0.035125 | 0.781333 |
| [PyEnsmallen](fit_pyensmallen.py) | 1.65373206781 | 3.2068e-05 | yes | 0.405250 | 0.434417 / 0.405250 / 0.386750 | 0.743500 |
| [Native C++](main.cpp) | 1.65373206782 | 3.2068e-05 | yes | 0.083042 | 0.086292 / 0.083042 / 0.082000 | 0.438916 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 34
.venv/bin/python tools/run.py aeraej-34
```

The runner checks `private/inputs/aeraej-34.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `b300d2e2610d291cb3b8b6d60db63af5eaab2574c28616ae6d51f8b70700d02e`
