"""Compile and run one paper's local source listings. Never overwrite archived results."""
import argparse
import csv
import hashlib
import json
import math
import os
from pathlib import Path
import random
import shlex
from statistics import median
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
PAPERS = ROOT / "papers"
ENGINES = ["statsmodels", "pyfixest", "crabbymetrics", "rust", "pyensmallen", "cpp"]
for var in ("RAYON_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "OMP_NUM_THREADS",
            "OPENBLAS_NUM_THREADS", "BLIS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[var] = "1"


def command(pid, engine):
    folder = PAPERS / pid
    if engine == "rust":
        target = ROOT / "rust" / "target"
        subprocess.run(["cargo", "build", "--quiet", "--release", "--locked",
                        "--manifest-path", PAPERS / "Cargo.toml", "--target-dir", target,
                        "--bin", pid], check=True)
        return [target / "release" / pid]
    if engine == "cpp":
        dest = ROOT / ".build" / pid
        dest.parent.mkdir(exist_ok=True)
        prefix = Path(os.environ.get("PREFIX", "/opt/homebrew"))
        cxx = shlex.split(os.environ.get("CXX", "c++"))
        subprocess.run([*cxx, "-std=c++17", "-O3", "-DNDEBUG", f"-I{prefix}/include",
                        folder / "main.cpp", f"-L{prefix}/lib", "-larmadillo", "-o", dest],
                       check=True)
        return [dest]
    return [sys.executable, folder / f"fit_{engine}.py"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("id", help="paper ID listed in selection.txt")
    parser.add_argument("--engine", choices=ENGINES, help="default: run all six")
    parser.add_argument("--input", type=Path, help="default: private/inputs/ID.csv")
    parser.add_argument("--reps", type=int, default=3)
    args = parser.parse_args()
    pid = args.id
    if pid not in (ROOT / "selection.txt").read_text().split() or args.reps < 1:
        parser.error("expected a registered paper and a positive repetition count")
    path = args.input or ROOT / "private" / "inputs" / f"{pid}.csv"
    if not path.is_file():
        parser.error(f"missing {path}; see papers/{pid}/README.md for the input builder")
    with (PAPERS / pid / "results.csv").open(encoding="utf-8", newline="") as f:
        archive = {r["engine"]: r for r in csv.DictReader(f)}
    with path.open("rb") as f:
        digest = hashlib.file_digest(f, "sha256").hexdigest()
    if {r["input_sha256"] for r in archive.values()} != {digest}:
        parser.error(f"{pid}: input bytes differ from the archived design (SHA-256 {digest})")
    engines = [args.engine] if args.engine else ENGINES.copy()
    random.Random("llvb-01-" + pid).shuffle(engines)
    changed = []
    for engine in engines:
        row = archive[engine]
        raw = subprocess.check_output([*command(pid, engine), path, str(args.reps)], text=True)
        data = json.loads(raw)
        b = data["beta"]
        times = data["fit_ms"]
        if (not math.isfinite(b) or len(times) != args.reps
                or not all(0 < t < math.inf for t in [*times, data["read_ms"]])):
            raise ValueError(f"invalid measurement: {pid}, {engine}")
        estimate = float(row["estimate"])
        delta = b - estimate
        gap = abs(b - float(row["target"]))
        if abs(delta) > 1e-7 * max(1, abs(estimate)):
            changed.append(engine)
        print(json.dumps(dict(id=pid, engine=engine, **data, median_fit_ms=median(times),
                              target=row["target"], abs_error=gap,
                              match=gap <= float(row["tol"]) + 1e-14,
                              archived_estimate=estimate, delta_vs_archive=delta),
                         allow_nan=False), flush=True)
    if changed:
        raise SystemExit(f"{pid}: estimates differ from archive: " + ", ".join(changed))


if __name__ == "__main__":
    main()
