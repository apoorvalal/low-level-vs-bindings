# Personal Retirement Accounts and Saving

Emma Aguila (2011) · [DOI: 10.1257/pol.3.4.1](https://doi.org/10.1257/pol.3.4.1)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-19) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 5 · t5_all_logtconsump

**a1a2** (`x0`) · Indexed table value: **0.009** · absolute tolerance: **0.0005**.

```text
logtconsump ~ a1 + a2 + a1a2 + age + totmen + nuclear + educd1 + educd2 + commsized1 + commsized2 + commsized3 + occd1 + occd2 + numjobs + aread1 + aread2 + aread3 + aread4 + totres + nchil + gender
```

6,055 design rows from 6,055 source observations. Regressor columns: 22. Fixed-effect dimensions: 0. Unit weights.

Source: DiD Replication Library, aeraej-19, Table 5 · t5_all_logtconsump; archived headline value.

Separate numerical reference: `0.0091460331458292` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 1.31e-13.
The fastest median fit was Native Rust at 0.8186 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 0.00914603314581 | 0.00014603 | yes | 2.119458 | 2.119458 / 2.074166 / 2.428250 | 1.643125 |
| [PyFixest](fit_pyfixest.py) | 0.00914603314568 | 0.00014603 | yes | 5.545416 | 5.545416 / 5.436208 / 5.655167 | 1.649125 |
| [Crabbymetrics](fit_crabbymetrics.py) | 0.00914603314579 | 0.00014603 | yes | 7.460417 | 7.419542 / 7.475250 / 7.460417 | 1.294041 |
| [Native Rust](main.rs) | 0.0091460331458 | 0.00014603 | yes | **0.818583** | 0.874666 / 0.818583 / 0.814833 | 3.894333 |
| [PyEnsmallen](fit_pyensmallen.py) | 0.00914603314581 | 0.00014603 | yes | 1.570375 | 1.613667 / 1.506083 / 1.570375 | 1.886000 |
| [Native C++](main.cpp) | 0.00914603314579 | 0.00014603 | yes | 1.490125 | 1.507875 / 1.490125 / 1.466791 | 2.905667 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 19
.venv/bin/python tools/run.py aeraej-19
```

The runner checks `private/inputs/aeraej-19.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `0745b493a4c49e67127bd47aa42a4fa526301b52c48eca39f0c103064777b75f`
