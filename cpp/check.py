"""Independent dense dummy-variable check. No input data required."""
import json
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import numpy as np


def launch(stem, y, w, fe, x):
    labels = ["y", "w", *[f"f{j}" for j in range(len(fe))],
              *[f"x{j}" for j in range(x.shape[1])]]
    np.savetxt(stem, np.column_stack([y, w, *fe, x]), delimiter=",",
               header=",".join(labels), comments="", fmt="%.17g")
    env = dict(os.environ, OPENBLAS_NUM_THREADS="1", VECLIB_MAXIMUM_THREADS="1")
    return subprocess.run([Path(__file__).resolve().with_name("bench-cpp"), stem, "3"],
                          text=True, capture_output=True, env=env)


def check(stem, y, w, fe, x):
    dummy = [(g[:, None] == np.unique(g)) for g in fe]
    design = np.column_stack([x, *dummy])
    root = np.sqrt(w)
    expected = np.linalg.lstsq(root[:, None] * design, root * y, rcond=None)[0][0]
    call = launch(stem, y, w, fe, x)
    assert call.returncode == 0, call.stderr
    result = json.loads(call.stdout)
    assert len(result["fit_ms"]) == 3 and min(result["fit_ms"]) > 0
    assert result["read_ms"] > 0
    np.testing.assert_allclose(result["beta"], expected, atol=2e-10, rtol=2e-10)
    print(f'{len(fe)} FE, {x.shape[1]} columns: |error|={abs(result["beta"]-expected):.3g}')


if __name__ == "__main__":
    rng = np.random.default_rng(27)
    n = 407
    x = rng.normal(size=(n, 3))
    w = np.exp(rng.normal(size=n))
    fe = [rng.integers(-2, k, size=n) * 107 for k in (24, 5, 4)]
    y = x @ [1.1, -3.4, 0.8] + rng.normal(size=n)
    y += np.sin(fe[0]) + 2 * np.cos(fe[1]) + np.tanh(fe[2])
    with TemporaryDirectory(dir=Path(__file__).resolve().parent) as tmp:
        f = Path(tmp, "data.csv")
        check(f, y, w, [], x)
        check(f, y, w, [], np.column_stack([x, np.ones(n)]))
        check(f, y, np.ones(n), fe[:1], x[:, :1])
        check(f, y, w, fe[:2], x)
        check(f, y, w, fe, x)
        check(f, y, w, fe, x * [1., .001, 1000.])
        check(f, np.zeros(n), w, fe[:2], x)
        for bad_w, bad_x in [(w * 0., x), (w, np.column_stack([x, x[:, 0]])),
                               (w, np.column_stack([x, np.ones(n)]))]:
            bad = launch(f, y, bad_w, fe, bad_x)
            assert bad.returncode != 0 and bad.stderr and not bad.stdout
            print("expected error:", bad.stderr.strip())
