# New Evidence on Information Disclosure through Restaurant Hygiene Grading

Daniel E. Ho; Zoe C. Ashwood; Cassandra Handan-Nader (2019) · [DOI: 10.1257/pol.20180230](https://doi.org/10.1257/pol.20180230)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-74) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 4 · t4_c2_m

**treatment.m** (`x0`) · Printed paper or manuscript: **-0.31** · absolute tolerance: **0.005**.

```text
logCount ~ treatment.m + treatment.v + m + v | geo.type.pk_chr + year.qtr_chr
```

1,320 design rows from 1,320 source observations. Regressor columns: 4. Fixed-effect dimensions: 2. Unit weights.

Source: Ho, Ashwood and Handan-Nader (2019), AEJ: Economic Policy 11(4), journal version, p. 419, Table 4, column (2), Foodborne × LA mandatory disclosure post-1998, JL model, 1995–99, N = 1,320. https://dho.stanford.edu/wp-content/uploads/AEJ_Published.pdf

Separate numerical reference: `-0.3073388393435` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 4.77e-15.
The fastest median fit was Native C++ at 0.1015 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | -0.307338839344 | 0.0026612 | yes | 0.378709 | 0.383083 / 0.378709 / 0.342541 | 0.708875 |
| [PyFixest](fit_pyfixest.py) | -0.307338839343 | 0.0026612 | yes | 3.840000 | 3.910917 / 3.840000 / 3.809084 | 0.545208 |
| [Crabbymetrics](fit_crabbymetrics.py) | -0.307338839344 | 0.0026612 | yes | 0.599583 | 0.621708 / 0.594625 / 0.599583 | 0.474416 |
| [Native Rust](main.rs) | -0.307338839343 | 0.0026612 | yes | 0.113583 | 0.120125 / 0.113583 / 0.110375 | 0.486916 |
| [PyEnsmallen](fit_pyensmallen.py) | -0.307338839343 | 0.0026612 | yes | 0.375583 | 0.405666 / 0.375583 / 0.350084 | 0.805667 |
| [Native C++](main.cpp) | -0.307338839343 | 0.0026612 | yes | **0.101458** | 0.103125 / 0.100459 / 0.101458 | 0.278417 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 74
.venv/bin/python tools/run.py aeraej-74
```

The runner checks `private/inputs/aeraej-74.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine cpp` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `48a4de2dddd97951868baa95f9088f714e7c3dd65293ce156edcdfd53bbb5264`
