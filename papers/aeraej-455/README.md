# Deregulation, Consolidation, and Efficiency: Evidence from US Nuclear Power

Lucas W. Davis; Catherine Wolfram (2012) · [DOI: 10.1257/app.4.4.194](https://doi.org/10.1257/app.4.4.194)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-455) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 2 col · headline

**divested** (`x0`) · Indexed table value: **10.1** · absolute tolerance: **0.05**.

```text
power ~ divested + age + age2 + age3 | reactorid + date
```

36,667 design rows from 36,667 source observations. Regressor columns: 3. Fixed-effect dimensions: 2. Uses nonuniform weights.

Age in days is a linear combination of commissioning and observation dates. Its linear term is absorbed by reactor and date effects. Age squared and cubed remain.

Source: DiD Replication Library, aeraej-455, Table 2 col · headline; archived headline value.

Separate numerical reference: `10.0611041114803` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 5.68e-14.
The fastest median fit was Native Rust at 5.6935 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 10.0611041115 | 0.038896 | yes | 17.123667 | 17.123667 / 17.108750 / 17.143208 | 3.880709 |
| [PyFixest](fit_pyfixest.py) | 10.0611041115 | 0.038896 | yes | 16.679125 | 16.837625 / 16.650959 / 16.679125 | 3.669000 |
| [Crabbymetrics](fit_crabbymetrics.py) | 10.0611041115 | 0.038896 | yes | 478.584542 | 478.584542 / 489.924625 / 411.948584 | 3.354875 |
| [Native Rust](main.rs) | 10.0611041115 | 0.038896 | yes | **5.693459** | 5.670041 / 5.693459 / 5.808791 | 11.442625 |
| [PyEnsmallen](fit_pyensmallen.py) | 10.0611041115 | 0.038896 | yes | 16.820917 | 17.345625 / 16.818750 / 16.820917 | 3.435125 |
| [Native C++](main.cpp) | 10.0611041115 | 0.038896 | yes | 10.560542 | 10.560542 / 10.592500 / 10.541708 | 7.961375 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 455
.venv/bin/python tools/run.py aeraej-455
```

The runner checks `private/inputs/aeraej-455.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `773590aef8e79a7b789d05fdd4cd2d4483deb6712d4f7022a24a98ffad3982a0`
