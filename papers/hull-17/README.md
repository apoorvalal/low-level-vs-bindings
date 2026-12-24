# Trading Nontradables: The Implications of Europe’s Job-Posting Policy

Muñoz (2024) · [DOI: 10.1093/qje/qjad032](https://doi.org/10.1093/qje/qjad032)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#hull-17) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## S17-P001 · TN-F2-ANNOTATED-SCALAR

**liberalization** (`x0`) · Printed paper or manuscript: **1.81** · absolute tolerance: **0.005**.

```text
Log bilateral postings ~ liberalization | pair + origin × year + destination × year
```

861 design rows from 861 source observations. Regressor columns: 1. Fixed-effect dimensions: 3.

Figure II gives a separately estimated scalar. It is not an arithmetic mean of the event-study coefficients.

Source: Figure II, annotation; Fig2.do lines 155–159; Hull archive S17-P001

Separate numerical reference: `1.812511126658458` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 1.33e-15.
The fastest median fit was Native C++ at 0.2485 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 1.81251112666 | 0.0025111 | yes | 0.877250 | 0.894667 / 0.861833 / 0.877250 | 0.404750 |
| [PyFixest](fit_pyfixest.py) | 1.81251112666 | 0.0025111 | yes | 3.950083 | 4.100709 / 3.831084 / 3.950083 | 0.653708 |
| [Crabbymetrics](fit_crabbymetrics.py) | 1.81251112666 | 0.0025111 | yes | 0.983125 | 1.022875 / 0.983125 / 0.981333 | 0.603125 |
| [Native Rust](main.rs) | 1.81251112666 | 0.0025111 | yes | 0.259667 | 0.252583 / 0.259833 / 0.259667 | 0.328375 |
| [PyEnsmallen](fit_pyensmallen.py) | 1.81251112666 | 0.0025111 | yes | 0.862041 | 0.886416 / 0.862041 / 0.845625 | 0.454250 |
| [Native C++](main.cpp) | 1.81251112666 | 0.0025111 | yes | **0.248500** | 0.274208 / 0.248500 / 0.247500 | 0.151834 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[Hull extractor](../../hull/extract.py) · requires the [original archive and prepared tables](../../hull/). See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
../.venv/bin/python hull/extract.py
.venv/bin/python tools/run.py hull-17
```

The runner checks `private/inputs/hull-17.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine cpp` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `7eed9827e7dd0d68fc314a0bed81c8879d816a4f22fa532301aacc2c4063fe28`
