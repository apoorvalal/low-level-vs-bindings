# How Punishment Severity Affects Jury Verdicts: Evidence from Two Natural Experiments

Anna Bindler; Randi Hjalmarsson (2018) · [DOI: 10.1257/pol.20170214](https://doi.org/10.1257/pol.20170214)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-63) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Appendix Table 3, A.i, col. 1

**not_death_punishable** (`x0`) · Printed paper or manuscript: **0.0917** · absolute tolerance: **5e-05**.

```text
guilty_jury_dummy ~ not_death_punishable | year + month + offencesubcat_cat
```

104,910 design rows from 104,910 source observations. Regressor columns: 1. Fixed-effect dimensions: 3. Unit weights.

Source: Online Appendix Table 3, panel A.i, col. 1 (no controls). https://assets.aeaweb.org/asset-server/files/6526.pdf

Separate numerical reference: `0.0917299821325792` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 1.48e-15.
The fastest median fit was Native Rust at 16.1140 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 0.0917299821326 | 2.9982e-05 | yes | 38.512542 | 38.312250 / 38.564792 / 38.512542 | 5.439667 |
| [PyFixest](fit_pyfixest.py) | 0.0917299821326 | 2.9982e-05 | yes | 33.388667 | 33.568667 / 33.388667 / 32.732041 | 4.873459 |
| [Crabbymetrics](fit_crabbymetrics.py) | 0.0917299821326 | 2.9982e-05 | yes | 225.052917 | 225.052917 / 223.319666 / 225.965208 | 5.525875 |
| [Native Rust](main.rs) | 0.0917299821326 | 2.9982e-05 | yes | **16.114000** | 16.162667 / 16.095417 / 16.114000 | 23.040208 |
| [PyEnsmallen](fit_pyensmallen.py) | 0.0917299821326 | 2.9982e-05 | yes | 38.897417 | 38.996709 / 38.897417 / 38.573916 | 5.362542 |
| [Native C++](main.cpp) | 0.0917299821326 | 2.9982e-05 | yes | 22.736834 | 22.713417 / 22.743250 / 22.736834 | 10.513667 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 63
.venv/bin/python tools/run.py aeraej-63
```

The runner checks `private/inputs/aeraej-63.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine rust` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `24676708dd544388a59c078192e994e385cb72dce831926eb4a0ff482551704f`
