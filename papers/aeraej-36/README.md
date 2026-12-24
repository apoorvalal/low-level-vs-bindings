# The Labor Market Impacts of Universal and Permanent Cash Transfers: Evidence from the Alaska Permanent Fund

Damon Jones; Ioana Marinescu (2022) · [DOI: 10.1257/pol.20190299](https://doi.org/10.1257/pol.20190299)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-36) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Appendix Table app_table_simpleDD (Washington Control) · app_simpleDD_c1

**statefip_f2:post_f1** (`x0`) · Indexed table value: **-0.008** · absolute tolerance: **0.0005**.

```text
employed ~ statefip_f * post_f
```

76 design rows from 76 source observations. Regressor columns: 4. Fixed-effect dimensions: 0. Unit weights.

Source: DiD Replication Library, aeraej-36, Appendix Table app_table_simpleDD (Washington Control) · app_simpleDD_c1; archived headline value.

Separate numerical reference: `-0.0082359082771093` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 7.38e-15.
The fastest median fit was Native Rust at 0.0015 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | -0.00823590827711 | 0.00023591 | yes | 0.164542 | 0.196167 / 0.164542 / 0.158959 | 0.440541 |
| [PyFixest](fit_pyfixest.py) | -0.0082359082771 | 0.00023591 | yes | 2.286333 | 2.461291 / 2.286333 / 2.259791 | 0.421709 |
| [Crabbymetrics](fit_crabbymetrics.py) | -0.00823590827711 | 0.00023591 | yes | 0.119917 | 0.137833 / 0.119917 / 0.114833 | 0.564584 |
| [Native Rust](main.rs) | -0.00823590827711 | 0.00023591 | yes | **0.001500** | 0.002375 / 0.001500 / 0.001500 | 0.067500 |
| [PyEnsmallen](fit_pyensmallen.py) | -0.00823590827711 | 0.00023591 | yes | 0.140541 | 0.169541 / 0.140541 / 0.132166 | 0.627375 |
| [Native C++](main.cpp) | -0.00823590827711 | 0.00023591 | yes | 0.003791 | 0.006833 / 0.003791 / 0.003250 | 0.037250 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 36
.venv/bin/python tools/run.py aeraej-36
```

The runner checks `private/inputs/aeraej-36.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `727f94f484d4154bfa82265d00b6638a995267d0a4d575aa48211952590a5dd5`
