# low-level-vs-bindings

How much does the choice of implementation change a regression coefficient or the time it takes to fit the model? This benchmark compares **one coefficient from each of 100 economics papers** across six implementations in Python, Rust and C++. All six receive the same rows, weights, regressors and fixed-effect identifiers for a given paper.

**[Browse all 100 papers](papers/)** · [Interactive report](https://lalten.org/pages/low-level-vs-bindings/) · [600 estimates and 1,800 timings](results/estimates.csv) · [Summary CSV](results/summary.csv)

Start with [Card & Krueger (1994)](papers/pub-ck94/) for a public-data example, [Greenstone & Hanna (2014)](papers/aeraej-35/) for weighted two-way fixed effects, or [Munnell (1990)](papers/cls-munnell90/) for the one rounding miss. Each folder has a README, `spec.json`, `results.csv` and six runnable source files. The data builders are shared. **12 papers have public input builders; 88 rely on the original replication archives.** All study-level results and timings can be inspected and verified without the microdata.

## Results

All six implementations agree on all 100 coefficients. Each hits **99 of 100** targets: 49/50 printed paper or manuscript values, 44/44 indexed table values and 6/6 high-precision archive values. For Munnell, the estimate is 0.155007005 against a printed 0.15. The gap exceeds the 0.005 tolerance by about 0.000007. This is a check of selected point estimates; standard errors, full tables and identification assumptions are outside its scope.

| Implementation | Median fit (ms) | Median read (ms) | Paired speed vs Statsmodels | Fastest on |
|:--|--:|--:|--:|--:|
| Native Rust | 0.457 | 1.256 | 3.19× | 59 |
| Native C++ | 0.517 | 0.676 | 2.22× | 36 |
| PyEnsmallen | 1.019 | 0.789 | 1.02× | 3 |
| Statsmodels | 1.023 | 0.797 | 1.00× | 0 |
| Crabbymetrics | 2.546 | 0.808 | 0.39× | 0 |
| PyFixest | 4.766 | 0.822 | 0.19× | 2 |

Each paper has equal weight. Paired speed is the median of the 100 within-paper ratios `Statsmodels fit / method fit`. The numerator and denominator are paired **before** taking the median. A value of 2 means half the fit time on the median paired comparison.

## The six toolchains

Links point to the same weighted city-by-year regression, so the inputs stay fixed while the implementation changes.

| Source | Execution path | What happens inside a fit |
|:--|:--|:--|
| [Statsmodels](papers/aeraej-35/fit_statsmodels.py) | Python baseline | NumPy removes fixed effects by cyclic weighted projections. Statsmodels `WLS.fit()` solves the transformed regression using its default pseudoinverse. |
| [PyFixest](papers/aeraej-35/fit_pyfixest.py) | Python API with Rust demeaning | `feols` parses the formula, uses Rust alternating projections (MAP) where fixed effects are present, solves and computes iid covariance. A design without fixed effects skips the Rust demeaning step. |
| [Crabbymetrics](papers/aeraej-35/fit_crabbymetrics.py) | Python bindings to Rust | `FixedEffectsOLS` or `OLS` receives arrays and weights. The coefficient comes from the Rust estimator's summary. The adapter handles the automatic intercept for designs without absorbed effects. |
| [Native Rust](papers/aeraej-35/main.rs) | Rust from CSV to coefficient | `csv` reads the table, `within` absorbs fixed effects with LSMR, `ndarray` stores and transforms the matrices, and `linfa-linear` fits least squares by QR without adding an intercept. |
| [PyEnsmallen](papers/aeraej-35/fit_pyensmallen.py) | Python bindings to C++ | NumPy absorbs effects. SciPy computes a thin QR factorization. C++ L-BFGS calls a Python objective and gradient on the observations. A triangular solve restores the original coefficient units. |
| [Native C++](papers/aeraej-35/main.cpp) | C++17 from CSV to coefficient | A native reader and weighted projections feed Armadillo for QR and linear algebra. ensmallen runs L-BFGS with a C++ objective and gradient. |

These are complete estimation paths. Differences in solver, scaling, projection, formula parsing and covariance work all affect runtime. The comparison cannot isolate the cost of crossing a language boundary.

## Setup

**Inspect the results with Python alone.** From the repository root, `python3 tools/verify.py` checks the 100 specifications, 600 results, timing medians, target comparisons and summary statistics against the paper folders. It requires no estimator packages or source data.

**Run the estimators.** Install [uv](https://docs.astral.sh/uv/), a recent stable Rust toolchain with Cargo and Rust 2024 edition support, a C++17 compiler, CMake, pkg-config, Armadillo, ensmallen, Git and curl. On macOS with Homebrew, Xcode command-line tools and Rust installed:

```sh
brew install uv cmake pkg-config armadillo ensmallen
export PREFIX="$(brew --prefix)"
export CMAKE_PREFIX_PATH="$PREFIX${CMAKE_PREFIX_PATH:+:$CMAKE_PREFIX_PATH}"
export PKG_CONFIG_PATH="$PREFIX/lib/pkgconfig:$PREFIX/share/pkgconfig${PKG_CONFIG_PATH:+:$PKG_CONFIG_PATH}"
uv sync --locked
```

On other platforms, use the corresponding development packages and set `PREFIX` to the native library prefix, e.g. `/usr`. The tested host was an Apple M4 with 16 GB of memory and macOS 26.7.3. The first sync builds the Python bindings from pinned public Git revisions.

### Run a public example

```sh
.venv/bin/python publicstudies/prepare.py
.venv/bin/python tools/run.py pub-ck94
```

The first command verifies the download hashes and constructs seven public designs. The second checks the input SHA-256 and runs the **paper's own programs**, compiling native code as needed. Expect about **2.32583119** for the New Jersey coefficient in Table 4(i), compared with the reported 2.33. The runner emits one JSON record per method with the fresh estimate, target status, deviation from the archived estimate and separate read and fit times. It leaves the archived measurements untouched.

To select one method, add `--engine` (one of `statsmodels`, `pyfixest`, `crabbymetrics`, `rust`, `pyensmallen` or `cpp`). Use `--input PATH` for a byte-identical CSV stored elsewhere. For example:

```sh
.venv/bin/python tools/run.py pub-ck94 --engine rust --reps 5
.venv/bin/python papers/pub-ck94/fit_statsmodels.py private/inputs/pub-ck94.csv 3
```

### Data access

| Collection | Papers | Input preparation |
|:--|--:|:--|
| [Public Python studies](publicstudies/prepare.py) | 7 | The command above uses [pinned downloads](publicstudies/downloads.json). |
| [Public R studies](classics/) | 5 | Install the listed R packages, then run `(cd classics && Rscript prepare.R)`. Try `.venv/bin/python tools/run.py cls-sdid21` for a two-way fixed-effects example. |
| [AER / AEJ](extract.R) | 68 | Requires the original replication workspace's trusted source frames and saved fits. The [He–Wang design](hewang.py) uses a prepared panel instead. |
| [Hull TWFE archive](hull/) | 20 | Requires the original microdata archive, configurations and prepared tables described in the linked notes. |

Run archive builders only with trusted source files. They expect the layout of the original replication workspace, with this repository inside it. Extractor manifests can contain additional candidates; [selection.txt](selection.txt) fixes the 100 study IDs. No research microdata, prepared design matrices, private archives or saved model objects are bundled here.

Each prepared CSV has numeric columns `y,w,f0,...,x0,x1,...`. Weights are positive (one for OLS), fixed-effect columns are optional integer group IDs, and `x0` is the target regressor. Controls and explicit constants follow it. Every method fits the same full-rank design and returns the coefficient in original units. The [study specifications](results/papers.json) distinguish design rows from source observations when a design is compressed or transformed.

## Measurement protocol

1. On each paper, run the six methods serially in a reproducibly shuffled order, with library and BLAS thread counts set to one. Read each CSV once per method and time that separately.
2. Warm up once, then measure three complete fits. Include model setup, projection, solution and coefficient extraction. Exclude launch, compilation, upstream data preparation and CSV parsing from the fit time. Reads can benefit from filesystem caching.
3. Report the median of the three wall-clock times. Each paper's CSV retains `rep1_ms`, `rep2_ms`, `rep3_ms`, `fit_ms` and `read_ms`, plus full-precision estimates, errors, targets, tolerances and the input hash.
4. For printed and indexed targets, allow half a unit in the last reported decimal place. For numerical archive targets, allow `1e-6 × max(1, |target|)`. The comparison adds a `1e-14` floating-point guard. A separate source coefficient, where available, is recorded as `source_ref`.
5. Compare the six estimates using their range divided by `max(1, |median estimate|)`. The agreement threshold is `1e-7`; the largest observed value is `1.22e-11`. Agreement between programs and matching an external target answer different questions.

### Versions and source layout

The measurement used Python 3.12.9, Statsmodels 0.15.0, PyFixest 0.60.0, [Crabbymetrics 0.9.1](https://github.com/apoorvalal/crabbymetrics/tree/cb3fcc0e8664cdbb6848d3998ddc4365d65740dc), [PyEnsmallen 0.4.5.dev2](https://github.com/apoorvalal/pyensmallen/tree/b7b46817cf5d3700b88d7df7f8644d784ed2389a), NumPy 2.5.5, SciPy 1.18.1 and pandas 3.1.2. See [uv.lock](uv.lock) for the public environment. Rust 1.94.1 used [locked release dependencies](rust/Cargo.lock). Apple Clang 17 compiled [C++](cpp/) with `-O3`, Armadillo 15.2.3 and ensmallen 3.11.0.

The archived times come from [benchmark.py](benchmark.py), [rust/src/main.rs](rust/src/main.rs) and [cpp/bench.cpp](cpp/bench.cpp). [tools/generate.py](tools/generate.py) isolates each Python method and adds paper-specific descriptions and input checks outside the timed fit. The native programs share a [Cargo manifest](papers/Cargo.toml) for Rust and use the same C++ build flags. To regenerate the paper folders from the archived results, run `python3 tools/generate.py` followed by `python3 tools/verify.py`.

For a full batch with prepared inputs, build the common programs with `cargo build --release --locked --manifest-path rust/Cargo.toml` and `make -C cpp`. Then `.venv/bin/python benchmark.py --force` writes fresh measurements to `private/runs/`. [collect_results.py](collect_results.py) is a full-roster publishing step: it replaces the aggregate result files. Use the [Quarto source bundle](https://lalten.org/pages/low-level-vs-bindings/source.zip) to rebuild the report and summary tables.
