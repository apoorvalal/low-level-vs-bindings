"""Audit the published snapshot without installing the estimators or reading microdata."""
import csv
import json
import math
import re
from collections import Counter, defaultdict
from pathlib import Path
from statistics import median, quantiles

ROOT = Path(__file__).resolve().parents[1]
ENGINES = {"statsmodels", "pyfixest", "crabbymetrics", "rust", "pyensmallen", "cpp"}
FILES = ["README.md", "main.rs", "main.cpp"] + [
    f"fit_{e}.py" for e in sorted(ENGINES - {"cpp", "rust"})
]


def check(condition, label):
    if not condition:
        raise SystemExit(f"Verification failed: {label}")


def read_csv(path):
    with path.open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        return reader.fieldnames, list(reader)


def check_folders(base, specs, header, groups):
    for pid, spec in specs.items():
        folder = base / pid
        for name in FILES:
            path = folder / name
            check(path.is_file() and path.stat().st_size > 0, path)
        check(json.loads((folder / "spec.json").read_text(encoding="utf-8")) == spec,
              f"{pid} specification")
        check(read_csv(folder / "results.csv") == (header, groups[pid]), f"{pid} CSV")


def check_results(base):
    papers = json.loads((base / "papers.json").read_text(encoding="utf-8"))
    specs = {p["id"]: p for p in papers}
    check(len(specs) == len(papers) == 100, "paper count or duplicate ID")
    check(Counter(p["kind"] for p in papers) == {"printed": 50, "indexed": 44, "numeric": 6},
          "reference categories")
    header, rows = read_csv(base / "estimates.csv")
    groups = defaultdict(list)
    for row in rows:
        groups[row["id"]].append(row)
    check(groups.keys() == specs.keys(), "paper IDs in estimates")

    times, reads, matches, wins = defaultdict(list), defaultdict(list), Counter(), Counter()
    spreads = []
    for pid, p in specs.items():
        fits = groups[pid]
        check(len(fits) == 6 and {r["engine"] for r in fits} == ENGINES, f"{pid} engines")
        hashes = {r["input_sha256"] for r in fits}
        check(len(hashes) == 1 and re.fullmatch("[a-f0-9]{64}", hashes.pop()), f"{pid} hash")
        betas, elapsed = [], {}
        for r in fits:
            e = r["engine"]
            label = f"{pid} / {e}"
            check(not r["error"] and all(r[k] == str(p[k]) for k in header[:15]),
                  f"{label} metadata")
            beta = float(r["estimate"])
            gap = abs(beta - float(p["target"]))
            hit = gap <= p["tol"] + 1e-14
            check(math.isfinite(beta) and float(r["abs_error"]) == gap and r["match"] == str(hit),
                  f"{label} target comparison")
            ref = p.get("reference")
            check((r["source_ref"], r["source_error"]) ==
                  (("", "") if ref is None else (str(ref), str(abs(beta - ref)))),
                  f"{label} archive comparison")
            reps = [float(r[f"rep{i}_ms"]) for i in (1, 2, 3)]
            t, read = float(r["fit_ms"]), float(r["read_ms"])
            check(t == median(reps) and all(0 < x < math.inf for x in reps + [read]),
                  f"{label} timing")
            betas.append(beta)
            elapsed[e] = t
            times[e].append(t)
            reads[e].append(read)
            matches[e] += hit
        wins.update(e for e, t in elapsed.items() if t == min(elapsed.values()))
        spreads.append((max(betas) - min(betas)) / max(1, abs(median(betas))))

    check(max(spreads) <= 1e-7, "cross-method agreement")
    _, summary = read_csv(base / "summary.csv")
    check(len(summary) == 6 and {s["engine"] for s in summary} == ENGINES, "summary engines")
    for s in summary:
        e = s["engine"]
        t = times[e]
        low, mid, high = quantiles(t, n=4, method="inclusive")
        ratios = [a / b for a, b in zip(times["statsmodels"], t)]
        expected = dict(estimated=len(t), matched=matches[e], paired_n=len(ratios),
                        median_fit_ms=mid, q25_ms=low, q75_ms=high, median_read_ms=median(reads[e]),
                        sum_fit_s=sum(t) / 1000, paired_speed=median(ratios), wins=wins[e])
        for key, value in expected.items():
            check(math.isclose(float(s[key]), value, rel_tol=1e-12), f"{e} / {key}")
    misses = {r["id"] for r in rows if r["match"] == "False"}
    check(misses == {"cls-munnell90"} and sum(matches.values()) == 594, "target misses")
    print(f"{len(rows)} estimates, {3 * len(rows)} timed fits, {sum(matches.values())} hits; "
          f"largest scaled coefficient spread {max(spreads):.3g}. All summary rows verified.")
    return specs, header, groups


if __name__ == "__main__":
    check_folders(ROOT / "papers", *check_results(ROOT / "results"))
    print("All 100 paper folders contain six sources and agree with the aggregate files.")
