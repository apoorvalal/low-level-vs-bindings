# Moderating Political Extremism: Single Round versus Runoff Elections under Plurality Rule

Massimo Bordignon; Tommaso Nannicini; Guido Tabellini (2016) · [DOI: 10.1257/aer.20131024](https://doi.org/10.1257/aer.20131024)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-110) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 3 · t3_panelA_r2

**t15000** (`x0`) · Indexed table value: **2.303** · absolute tolerance: **0.0005**.

```text
number_parties ~ t15000 | id_city_istat + year_election
```

2,027 design rows from 2,027 source observations. Regressor columns: 1. Fixed-effect dimensions: 2. Unit weights.

Source: DiD Replication Library, aeraej-110, Table 3 · t3_panelA_r2; archived headline value.

Separate numerical reference: `2.30333451576663` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 4.44e-15.
The fastest median fit was Native Rust at 0.3371 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 2.30333451596 | 0.00033452 | yes | 3.839791 | 3.803916 / 3.842584 / 3.839791 | 0.481208 |
| [PyFixest](fit_pyfixest.py) | 2.30333451596 | 0.00033452 | yes | 5.047292 | 5.092458 / 5.047292 / 4.915666 | 0.413500 |
| [Crabbymetrics](fit_crabbymetrics.py) | 2.30333451596 | 0.00033452 | yes | 2.004000 | 2.041250 / 2.004000 / 1.988584 | 0.650375 |
| [Native Rust](main.rs) | 2.30333451596 | 0.00033452 | yes | **0.337083** | 0.336416 / 0.337083 / 0.348125 | 0.579166 |
| [PyEnsmallen](fit_pyensmallen.py) | 2.30333451596 | 0.00033452 | yes | 3.894250 | 3.921791 / 3.894250 / 3.881000 | 0.423750 |
| [Native C++](main.cpp) | 2.30333451596 | 0.00033452 | yes | 1.466833 | 1.472875 / 1.466833 / 1.461791 | 0.193833 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 110
.venv/bin/python tools/run.py aeraej-110
```

The runner checks `private/inputs/aeraej-110.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `15d20c2da66448459122c06b00e9237b30da5b6ec071b8ed0e997f3391faaba8`
