# Do College Graduates Serving as Village Officials Help Rural China?

Guojun He; Shaoda Wang (2017) · [DOI: 10.1257/app.20160079](https://doi.org/10.1257/app.20160079)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-159) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 5, Panel A, col. 1

**cgvo** (`x0`) · Printed paper or manuscript: **0.19** · absolute tolerance: **0.005**.

```text
l_subsidy_rate ~ cgvo | v_id + year
```

2,102 design rows from 2,102 source observations. Regressor columns: 1. Fixed-effect dimensions: 2. Unit weights.

Table sample before any treatment-reversal filters. The author Stata benchmark is 0.1941734614.

Source: Table 5, column 1, CGVO on log subsidized population, N=2,102 (AEJ: Applied Economics, p. 205). https://www.sdwang.org/uploads/4/4/8/5/44856715/cgvo-aejapp-published-all.pdf#page=20

Separate numerical reference: `0.19417346141066982` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 3.05e-16.
The fastest median fit was Native Rust at 0.1935 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 0.194173461411 | 0.0041735 | yes | 0.651000 | 0.677167 / 0.651000 / 0.645333 | 0.455625 |
| [PyFixest](fit_pyfixest.py) | 0.194173461411 | 0.0041735 | yes | 3.933959 | 4.322042 / 3.933959 / 3.624875 | 0.742583 |
| [Crabbymetrics](fit_crabbymetrics.py) | 0.194173461411 | 0.0041735 | yes | 1.422958 | 1.483500 / 1.422958 / 1.421916 | 0.721375 |
| [Native Rust](main.rs) | 0.194173461411 | 0.0041735 | yes | **0.193458** | 0.201458 / 0.193458 / 0.190000 | 0.757708 |
| [PyEnsmallen](fit_pyensmallen.py) | 0.194173461411 | 0.0041735 | yes | 0.655583 | 0.679417 / 0.655583 / 0.645125 | 0.500833 |
| [Native C++](main.cpp) | 0.194173461411 | 0.0041735 | yes | 0.237417 | 0.239833 / 0.235750 / 0.237417 | 0.325250 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[Panel exporter](../../hewang.py) · requires the original He–Wang panel and PyArrow. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
mkdir -p private/inputs
../.venv/bin/python hewang.py
.venv/bin/python tools/run.py aeraej-159
```

The runner checks `private/inputs/aeraej-159.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `0e6a2d6fcab3a3daeb7c8b3ed1d7825e9bdc7a2296a3acb3dcff50b798d20ef3`
