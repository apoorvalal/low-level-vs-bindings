# A Letter and Encouragement: Does Information Increase Postsecondary Enrollment of UI Recipients?

Andrew Barr; Sarah Turner (2018) · [DOI: 10.1257/pol.20160570](https://doi.org/10.1257/pol.20160570)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-544) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 4, col. 1 (2016 manuscript)

**pos_letter** (`x0`) · Printed paper or manuscript: **0.025** · absolute tolerance: **0.0005**.

```text
train ~ pos_letter + i(sex) + i(age) + i(race) | ym_first + fips
```

5,154 design rows from 5,154 source observations. Regressor columns: 28. Fixed-effect dimensions: 2. Unit weights.

Source: BAM training enrollment, Pell letter, N=5,154; Table 4, column 1 in Barr and Turner’s August 2016 manuscript (table numbering differs in the archive). https://people.it.tamu.edu/~abarr/Barr_Turner_Pell_8_18_2016.pdf#page=36

Separate numerical reference: `0.0247694454060583` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 2.26e-16.
The fastest median fit was Native Rust at 5.9867 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 0.0247694454061 | 0.00023055 | yes | 13.183125 | 13.183125 / 13.196708 / 13.154541 | 1.420417 |
| [PyFixest](fit_pyfixest.py) | 0.0247694454061 | 0.00023055 | yes | 13.645208 | 13.598292 / 13.746292 / 13.645208 | 1.368875 |
| [Crabbymetrics](fit_crabbymetrics.py) | 0.0247694454061 | 0.00023055 | yes | 33.515292 | 33.515292 / 33.486792 / 33.841333 | 1.744625 |
| [Native Rust](main.rs) | 0.0247694454061 | 0.00023055 | yes | **5.986667** | 5.850334 / 5.986667 / 6.007250 | 3.618958 |
| [PyEnsmallen](fit_pyensmallen.py) | 0.0247694454061 | 0.00023055 | yes | 12.729666 | 12.729666 / 12.827416 / 12.724166 | 1.496458 |
| [Native C++](main.cpp) | 0.0247694454061 | 0.00023055 | yes | 8.043125 | 8.036209 / 8.043125 / 8.066208 | 2.898792 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 544
.venv/bin/python tools/run.py aeraej-544
```

The runner checks `private/inputs/aeraej-544.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `a36833ee406c2efc2e461598f247dba1017e29f1cc852d04739b2c239408ed0c`
