# Human Capital Persistence and Development

Rudi Rocha; Claudio Ferraz; Rodrigo R. Soares (2017) · [DOI: 10.1257/app.20150532](https://doi.org/10.1257/app.20150532)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-224) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 6 · t6_c3_1940

**IyeaXset_1940** (`x0`) · Indexed table value: **0.068** · absolute tolerance: **0.0005**.

```text
sh_lit ~ y1920 + y1940 + IyeaXset_1920 + IyeaXset_1940 + Iyea_geo_lat_72_1920 + Iyea_geo_long_72_1920 + Iyea_geo_altitude_72_1920 + Iyea_geo_distk_72_1920 + Iyea_geo_solo_slat_72_1920 + Iyea_geo_lat_72_1940 + Iyea_geo_long_72_1940 + Iyea_geo_altitude_72_1940 + Iyea_geo_distk_72_1940 + Iyea_geo_solo_slat_72_1940 + Iyea_sh_foreign72_1920 + Iyea_sh_slaves72_1920 + Iyea_sh_child_school72_1920 + Iyea_sh_foreign72_1940 + Iyea_sh_slaves72_1940 + Iyea_sh_child_school72_1940 | cod72
```

264 design rows from 264 source observations. Regressor columns: 20. Fixed-effect dimensions: 1. Unit weights.

Source: DiD Replication Library, aeraej-224, Table 6 · t6_c3_1940; archived headline value.

Separate numerical reference: `0.0683807582287613` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 2.25e-15.
The fastest median fit was Native C++ at 0.0620 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 0.0683807582288 | 0.00038076 | yes | 0.377500 | 0.422625 / 0.377500 / 0.366666 | 0.771333 |
| [PyFixest](fit_pyfixest.py) | 0.0683807582288 | 0.00038076 | yes | 4.746917 | 4.746917 / 4.762292 / 4.683958 | 0.683750 |
| [Crabbymetrics](fit_crabbymetrics.py) | 0.0683807582288 | 0.00038076 | yes | 0.506167 | 0.506167 / 0.563833 / 0.450500 | 0.574625 |
| [Native Rust](main.rs) | 0.0683807582288 | 0.00038076 | yes | 0.154750 | 0.163458 / 0.154750 / 0.152917 | 0.291459 |
| [PyEnsmallen](fit_pyensmallen.py) | 0.0683807582288 | 0.00038076 | yes | 0.308042 | 0.321958 / 0.308042 / 0.292750 | 0.504166 |
| [Native C++](main.cpp) | 0.0683807582288 | 0.00038076 | yes | **0.062000** | 0.071250 / 0.062000 / 0.059000 | 0.194709 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 224
.venv/bin/python tools/run.py aeraej-224
```

The runner checks `private/inputs/aeraej-224.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine cpp` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `542b91926c8729591db30f3846b7e5bb0a459386bda9e2a3c9c5de3c95d90310`
