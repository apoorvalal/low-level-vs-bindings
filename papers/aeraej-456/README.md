# Reexamining the Impact of Family Planning Programs on US Fertility: Evidence from the War on Poverty and the Early Years of Title X

Martha J. Bailey (2012) · [DOI: 10.1257/app.4.2.62](https://doi.org/10.1257/app.4.2.62)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-456) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 3 col · headline

**fp_on2** (`x0`) · Printed paper or manuscript: **-1.22** · absolute tolerance: **0.005**.

```text
gfr_nonint ~ fp_on_2 + fp_on_1 + fp_on1 + fp_on2 + fp_on3 + fp_on4 + R_tranpcret + R_tranpcmcare1 + R_tranpcpa1 + D_pct59incge10k_t + D_pct59inclt3k_t + D_60pctnonwhit_t + D_60pctrurf_t + D_60pcturban_t + D_60pctmt64years_t + D_60pctlt5years_t + allprov | fips + year^stfips
```

91,110 design rows from 91,110 source observations. Regressor columns: 17. Fixed-effect dimensions: 2. Uses nonuniform weights.

Source: Table 3, panel A, column 3, family planning grant years 6–10, weighted; N=91,110 (PubMed Central author manuscript). https://pmc.ncbi.nlm.nih.gov/articles/PMC3348617/#T3

Separate numerical reference: `-1.21690723783793` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 8.73e-14.
The fastest median fit was Native Rust at 32.0941 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | -1.21690723784 | 0.0030928 | yes | 38.271792 | 38.271792 / 38.182166 / 38.416792 | 13.760375 |
| [PyFixest](fit_pyfixest.py) | -1.21690723784 | 0.0030928 | yes | 42.953333 | 42.953333 / 43.259000 / 41.730167 | 13.753583 |
| [Crabbymetrics](fit_crabbymetrics.py) | -1.21690723784 | 0.0030928 | yes | 19153.574500 | 18457.775833 / 19153.574500 / 19353.868625 | 14.226833 |
| [Native Rust](main.rs) | -1.21690723784 | 0.0030928 | yes | **32.094125** | 32.702417 / 31.899834 / 32.094125 | 66.219625 |
| [PyEnsmallen](fit_pyensmallen.py) | -1.21690723784 | 0.0030928 | yes | 34.100750 | 34.045708 / 34.100750 / 34.103500 | 12.056042 |
| [Native C++](main.cpp) | -1.21690723784 | 0.0030928 | yes | 32.405208 | 32.447792 / 32.405208 / 32.286875 | 65.612000 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 456
.venv/bin/python tools/run.py aeraej-456
```

The runner checks `private/inputs/aeraej-456.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `84734e44e9f64bf00a5ba54e1a35156c1ae38d11000d0e460c8e1b725b064f5a`
