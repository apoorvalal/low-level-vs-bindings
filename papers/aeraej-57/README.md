# Giving Mom a Break: The Impact of Higher EITC Payments on Maternal Health

William N. Evans; Craig L. Garthwaite (2014) · [DOI: 10.1257/pol.6.2.258](https://doi.org/10.1257/pol.6.2.258)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-57) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 3, Simple, At work

**dd_treatment** (`x0`) · Printed paper or manuscript: **0.0170** · absolute tolerance: **5e-05**.

```text
at_work ~ twoplus_kids + eitc_expand + dd_treatment
```

82,907 design rows from 82,907 source observations. Regressor columns: 4. Fixed-effect dimensions: 0. Unit weights.

The deposited at_work indicator records employment or self-employment. Its pre-expansion treatment mean is 0.580. Labor-force participation would also count job seekers.

Source: Table 3, p. 271, At work, Simple (82,907 observations). https://www.kellogg.northwestern.edu/faculty/garthwaite/htm/Evans_Garthwaite_EITC.pdf

Separate numerical reference: `0.0170409006147128` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 2.46e-13.
The fastest median fit was Native Rust at 0.9777 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 0.0170409006145 | 4.0901e-05 | yes | 3.214125 | 3.360917 / 3.214125 / 3.189667 | 3.476708 |
| [PyFixest](fit_pyfixest.py) | 0.0170409006148 | 4.0901e-05 | yes | 9.781875 | 9.781875 / 10.039959 / 9.740000 | 3.357291 |
| [Crabbymetrics](fit_crabbymetrics.py) | 0.0170409006146 | 4.0901e-05 | yes | 6.834792 | 7.031709 / 6.834792 / 6.763417 | 3.660750 |
| [Native Rust](main.rs) | 0.0170409006146 | 4.0901e-05 | yes | **0.977708** | 0.986750 / 0.974167 / 0.977708 | 17.582542 |
| [PyEnsmallen](fit_pyensmallen.py) | 0.0170409006146 | 4.0901e-05 | yes | 4.244000 | 4.244000 / 4.244000 / 4.195542 | 3.356875 |
| [Native C++](main.cpp) | 0.0170409006147 | 4.0901e-05 | yes | 3.566333 | 3.673042 / 3.566333 / 3.539000 | 7.940333 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 57
.venv/bin/python tools/run.py aeraej-57
```

The runner checks `private/inputs/aeraej-57.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `f36679b27aba8c9ef20943e88304c7f40689c26e67224c96ee2495af098e56b5`
