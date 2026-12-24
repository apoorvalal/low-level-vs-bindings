# The Berlin Stock Exchange in Imperial Germany: A Market for New Technology?

Sibylle Lehmann-Hasemeyer; Jochen Streb (2016) · [DOI: 10.1257/aer.20150626](https://doi.org/10.1257/aer.20150626)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-164) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 2 · IPOyear 15

**IPOyear::15** (`x0`) · Printed paper or manuscript: **0.423** · absolute tolerance: **0.0005**.

```text
Patente ~ i(IPOyear, ref = 11) + i(year) | nr
```

5,039 design rows from 5,039 source observations. Regressor columns: 35. Fixed-effect dimensions: 1. Unit weights.

Event-time coefficient four steps beyond the omitted IPOyear = 11 category, from the archive figure specification.

Source: Lehmann-Hasemeyer and Streb, AER 106(11), 2016, p. 3565, Table 2, column (2), “IPO + 4 years,” all newly granted patents, all IPOs, firm and year fixed effects. N = 5,039 (474 firms). https://madoc.bib.uni-mannheim.de/41413/1/aer.20150626.pdf

Separate numerical reference: `0.423005534813873` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 1.28e-13.
The fastest median fit was Native C++ at 2.8080 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 0.423005534814 | 5.5348e-06 | yes | 3.324875 | 3.360958 / 3.324875 / 3.292334 | 1.619584 |
| [PyFixest](fit_pyfixest.py) | 0.423005534814 | 5.5348e-06 | yes | 8.928042 | 9.019500 / 8.928042 / 8.282042 | 1.913375 |
| [Crabbymetrics](fit_crabbymetrics.py) | 0.423005534814 | 5.5348e-06 | yes | 18.240708 | 18.357416 / 18.240708 / 18.097542 | 1.566875 |
| [Native Rust](main.rs) | 0.423005534814 | 5.5348e-06 | yes | 3.694333 | 3.678916 / 3.694333 / 3.729667 | 3.935917 |
| [PyEnsmallen](fit_pyensmallen.py) | 0.423005534814 | 5.5348e-06 | yes | 2.874666 | 2.896458 / 2.874666 / 2.846542 | 1.851459 |
| [Native C++](main.cpp) | 0.423005534814 | 5.5348e-06 | yes | **2.808041** | 2.814583 / 2.808041 / 2.806292 | 3.651125 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 164
.venv/bin/python tools/run.py aeraej-164
```

The runner checks `private/inputs/aeraej-164.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine cpp` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `8c18c8ed5a9448e3422c5414a5de06f381fbd304c1ee0f59b14ecbf361c3fcaa`
