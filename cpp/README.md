# Native C++ weighted least squares

Build with a C++17 compiler, Armadillo and ensmallen. The benchmark host uses
Apple clang 17, Homebrew Armadillo 15.2.3 (OpenBLAS), and ensmallen 3.11.0.

```sh
make -C cpp                # override PREFIX=/usr or similar on other systems
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 cpp/bench-cpp input.csv 3
make -C cpp check PYTHON="$(pwd)/.venv/bin/python"    # synthetic check requires NumPy
```

The header is `y,w,f0,...,x0,...`, where zero or more consecutive integer FE
codes precede one or more regressors. Use positive weights, or ones for OLS.
All data rows must be unquoted, finite decimal numbers. FE labels must be
integers with magnitude below 2^53. There is no implicit intercept. Include an
explicit intercept column only for a design with no fixed effects.

The JSON coefficient `beta` is the slope of `x0`. The `read_ms` clock covers
one CSV parse. After an untimed warm-up, each `fit_ms` measurement includes
group indexing, weighted projections, RMS scaling, QR preconditioning,
L-BFGS and coefficient recovery from the in-memory columns. Neither time
includes process startup.

Each sweep subtracts the weighted means for each fixed-effect dimension
from both outcome and regressors. With multiple blocks, the largest absolute
group correction over a sweep must be at most 1e-12 in units of initial
weighted column RMS; 10,000 sweeps is the cap. A single block is exact in
one pass. Premultiply the projected columns by the square roots of weights
normalized to mean one and rescale to unit RMS. For a thin factorization
X = Q R, ensmallen optimizes 0.5 times the squared norm of Q theta minus y
from zero. Armadillo solves R b = theta and restores the original units.
A projected gradient norm above 1e-10 times the square root of sample size
fails the fit. Absorbed or numerically dependent columns are rejected;
the program does not choose which regressors to drop. Matrices are dense.

`check.py` compares with an independent NumPy fit using explicit indicators
on randomized unbalanced data with zero through three FE dimensions and
exercises rejection of invalid weights, collinearity and absorbed regressors.
