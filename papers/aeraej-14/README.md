# Taxation and International Migration of Superstars: Evidence from the European Football Market

Henrik Jacobsen Kleven; Camille Landais; Emmanuel Saez (2013) · [DOI: 10.1257/aer.103.5.1892](https://doi.org/10.1257/aer.103.5.1892)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-14) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Figure A7 · DiD

**DD** (`x0`) · High-precision archive value: **0.105009477586** · absolute tolerance: **1e-06**.

```text
playabr ~ treatment + period + DD
```

20 design rows from 20 source observations. Regressor columns: 4. Fixed-effect dimensions: 0. Unit weights.

The archive gives a numerical figure contrast rather than a printed table cell.

Source: Figure A7, Greece. The web appendix (p. 45) describes a 10 percentage point estimate; the annotation is an elasticity. The benchmark uses the archived raw contrast. https://www.aeaweb.org/aer/data/aug2013/20110734_app.pdf

Separate numerical reference: `0.105009477585554` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 2.22e-16.
The fastest median fit was Native Rust at 0.0013 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 0.105009477586 | 4.4593e-13 | yes | 0.157000 | 0.191375 / 0.154209 / 0.157000 | 0.362584 |
| [PyFixest](fit_pyfixest.py) | 0.105009477586 | 4.4571e-13 | yes | 2.452917 | 2.672292 / 2.452917 / 2.387500 | 0.654333 |
| [Crabbymetrics](fit_crabbymetrics.py) | 0.105009477586 | 4.458e-13 | yes | 0.135958 | 0.166750 / 0.135958 / 0.125875 | 0.755042 |
| [Native Rust](main.rs) | 0.105009477586 | 4.458e-13 | yes | **0.001333** | 0.001834 / 0.001333 / 0.001292 | 0.054375 |
| [PyEnsmallen](fit_pyensmallen.py) | 0.105009477586 | 4.4589e-13 | yes | 0.140250 | 0.181291 / 0.140250 / 0.125625 | 0.351666 |
| [Native C++](main.cpp) | 0.105009477586 | 4.458e-13 | yes | 0.003542 | 0.006167 / 0.003542 / 0.002958 | 0.033541 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 14
.venv/bin/python tools/run.py aeraej-14
```

The runner checks `private/inputs/aeraej-14.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `f7cb734917aa07fcc7d39e384ebbf549e636267f8a2b1ad36d3f1d6070f0dbc3`
