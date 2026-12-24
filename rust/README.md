# Native Rust least squares

Run from this directory with Rust 1.94.1 (tested on arm64 macOS):

```sh
cargo test --release --locked
cargo build --release --locked
target/release/bench-rust PATH_TO_CSV 3
```

The CSV header is `y,w,f0,f1,x0,x1` for a model with two factors and two
regressors. Both sequences are zero-based and contiguous; the factors may be
absent. Labels are integer IDs, weights are finite and positive (ones for OLS),
and all rows must be complete. Supply a column of ones when an explicit
intercept is required. The slope design must be full rank after absorption:
prepare the same nonredundant columns for every implementation. The solver
rejects individually absorbed columns and reports convergence failures; Linfa's
unpivoted QR is not a numerical rank test for nearly collinear controls.

The JSON output reports the coefficient on `x0` in original units, CSV parsing
and categorical encoding time (`read_ms`), and one entry per measured fit
(`fit_ms`, milliseconds). A single untimed warm-up precedes these fits.
Each fit rebuilds the weighted `within` solver on one Rayon worker, solves
all columns with LSMR tolerance 1e-12, applies square-root weights and
weighted RMS scaling using `ndarray`, and runs Linfa linear regression
without an additional intercept. With no factors the raw columns proceed
directly to the weighting step. Compilation, process startup, I/O and JSON
serialization are outside the fit timer. No standard errors are computed.
