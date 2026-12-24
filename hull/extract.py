"""Rebuild matched point-estimate designs from the local Hull snapshot.

Run from the benchmark with ../.venv/bin/python hull/extract.py. Requires
numpy, scipy, pandas and pyarrow, the parent project's reviewed configurations,
its prepared Parquets, twfe-replication/data and the unmodified private ZIP.
No network, remote volume, or microdata redistribution is required.
"""
import csv
import io
import json
from pathlib import Path
from zipfile import ZipFile

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
INPUT = HERE.parent / "private" / "inputs"
RELEASE = ROOT / "twfe-replication" / "data"
PREFIX = "twfe-microdata-replication-private/"
ONHAND = "outputs/expansion_onhand_2026_10_07/combined/comparison.csv"
CORPORATE = "outputs/corporate_published_clusters_2026_10_07/comparison.csv"

# specification number, target precision in the archive, term, displayed formula
TARGETS = {
    1: (13, "0.127", "new curriculum", "Central-government trust ~ new curriculum | province + entry cohort"),
    2: (1, "-0.0122", "shock_top1chaironly", "capex_scaled ~ shock_top1chaironly | firm + year"),
    3: (1, "-0.017", "shock_top1chaironly", "chgemploy ~ shock_top1chaironly | firm + year"),
    4: (1, "0.000896", "Phone", "Auditor assessment ~ Phone | firm + round"),
    5: (1, "0.00139", "daudited", "Police crackdown ~ daudited | municipality + year"),
    6: (1, "0.164", "railroad access", "Log real agricultural income/acre ~ railroad access | district + year"),
    7: (1, "0.354", "cable × connected", "asinh(internet speed) ~ cable × connected | location + country × year"),
    8: (1, "2.579", "copyright protection", "All operas ~ 0 + copyright protection + 7 state and 130 year indicators"),
    9: (7, "0.19", "vertical integration", "Log trips per fishing season ~ integration | boat + season"),
    10: (1, "0.131", "Forty-Eighter presence", "German-language newspaper ~ current presence | town + state × year"),
    11: (1, None, "mean of post coefficients 0–5", "Co-comment indicator ~ event times −5:−2 and 0:5 | pair + year"),
    12: (1, "-0.008", "post first election", "Land expropriation ~ post first election | village + province × year"),
    13: (3, "0.0000", "aligned_pres", "Transfer away from D.C. (SES sample) ~ aligned_pres | worker + quarter"),
    14: (1, "0.041", "film exposure", "Any Navy enlistment ~ film exposure | county + month"),
    15: (2, "-14.339", "After", "OxyContin units ~ After | pharmacy + date"),
    16: (8, "-10.042645", "hospital support", "Infant mortality, % of untreated mean ~ support | county + year; births as weights"),
    17: (1, "1.81", "liberalization", "Log bilateral postings ~ liberalization | pair + origin × year + destination × year"),
    18: (12, "0.289", "fiscal reform", "Log gains in connected rulers through daughters’ marriages ~ reform | polity + year"),
    19: (1, "-0.156", "itt_quota", "num_accident ~ itt_quota | intersection + day"),
    20: (1, None, "mean dynamic ATT, horizons 0–20", "Change in asinh(ffmsy) from g−1 ~ treated cohort | cohort × horizon; not-yet-treated controls"),
    21: (10, "0.048", "full clearance (imputation ATT)", "Lit (raw DMSP) ~ geography × year | locality + province × year on untreated rows; mean treated residual"),
    22: (74, "-3.523", "security-force link", "Sabotage spills within 15 km ~ security-force link | oil field + year"),
}
NOTES = {
    3: "The archive supplies 166,729 usable firm-years versus 166,736 printed. This checks the coefficient, not the reported sample count.",
    8: "Literal no-constant design: omit state 1 and year 1770. Absorbing two unrestricted effects would change this coefficient.",
    9: "The native sample has 12,911 observations versus 12,992 in the table. This checks the coefficient, not the reported sample count.",
    11: "The archive reconstructs the six-horizon mean from the figure specification; it is not a printed scalar. Exact frequency weights for 121,816,576 pair-years. Relative year −1 is omitted.",
    13: "The printed estimate rounds to zero. The archive provides a nonzero unrounded reference.",
    15: "5,055,761 pharmacy records compressed by exact date and treatment histories. Each cell is a weighted outcome mean. This preserves the point coefficient but does not reproduce clustered inference.",
    16: "The reference is the published figure’s saved source coordinate from sr_output_vary_spec.txt, not a number transcribed from the graphic. Birth-weighted percent of the untreated mean.",
    17: "Figure II gives a separately estimated scalar. It is not an arithmetic mean of the event-study coefficients.",
    21: "BJS imputation on 19,814 locality-years. Regress the 14,322 untreated observations plus two contrast rows that encode the average of 5,492 treated residuals. The archive’s tight-tolerance reference is 0.0482499551; the original Stata fit was 0.0482507689. Both round to 0.048. Construction of the contrast and the geographic basis precedes timing.",
    20: "The archive reconstructs an equal-weight mean of 21 post-treatment horizons. No scalar was printed. Stack stock-country changes; within each comparison, equalize treatment and donor mass. Weight comparisons by cohort size within horizon.",
}


def table(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def zipped(z, path):
    with z.open(PREFIX + path) as raw:
        return list(csv.DictReader(io.TextIOWrapper(raw, encoding="utf-8-sig")))


def read_design(z, key):
    cfg = json.loads((ROOT / "configs" / "archive" / f"{key}.json").read_text())
    path = cfg["data"]
    if key == "S07-P001":
        # "NA" is the country code for Namibia. The default CSV NA parser
        # swallowed that label in the historical Parquet preparation.
        with z.open(PREFIX + "outputs/estimation_2026_10_06/group_b/FIA-T2-C1_original.csv") as raw:
            df = pd.read_csv(raw, keep_default_na=False)
        assert df.country.eq("NA").sum() == 20
        df["archive_time_fe"] = df.country + "__" + df.calendar_year.astype(str)
    elif path.startswith("repl-archives/"):
        with z.open(path.split("/", 1)[1]) as data:
            df = pd.read_csv(data)
    else:
        df = pd.read_parquet(ROOT / path)
    return df, cfg


def compress_pharmacies(df):
    # Within-unit transformed date and treatment columns are identical for units
    # with identical date/treatment histories. Weighted means therefore preserve
    # their cross products with the within-unit outcome (including duplicates).
    df = df[["unit", "time", "d", "y"]].sort_values(["unit", "time", "d"])
    ids = df.unit.to_numpy()
    cuts = np.r_[0, np.flatnonzero(ids[1:] != ids[:-1]) + 1, len(ids)]
    pairs = df[["time", "d"]].to_numpy(dtype=np.int16)
    histories = [pairs[i:j].tobytes() for i, j in zip(cuts, cuts[1:])]
    groups = {h: i for i, h in enumerate(dict.fromkeys(histories))}
    df["unit"] = np.repeat([groups[h] for h in histories], np.diff(cuts))
    return df.groupby(["unit", "time", "d"], as_index=False).agg(
        y=("y", "mean"), weight=("y", "size")
    )


def credit_changes(df):
    # Weighted cell-FE slope = sum_j n_j^T n_j^C/(n_j^T+n_j^C) * DID_j,
    # normalized by the total of those weights. n here denotes weighted mass.
    y = df.pivot(index="unit", columns="time", values="y")
    g = df.groupby("unit").cohort.first().reindex(y.index).replace(0, np.inf)
    cohorts = sorted(t for t in set(g) if y.columns.min() < t <= y.columns.max())
    blocks = []
    for h in range(21):
        eligible = [t for t in cohorts if t + h in y and (g > t+h).any()]
        total = g.isin(eligible).sum()
        for t in eligible:
            tr, co = g == t, g > t + h
            change = y[t+h] - y[t-1]
            mass = tr.sum() / total
            blocks.append(pd.DataFrame({
                "y": change[tr | co], "d": tr[tr | co].astype(int), "cell": len(blocks),
                "weight": np.where(tr[tr | co], mass / tr.sum(), mass / co.sum())
            }))
    return pd.concat(blocks, ignore_index=True)


def landmines(df, cfg):
    """Encode the mean treated imputation residual as the first LS slope.

    U and T denote untreated and treated rows, F the two FE blocks, B the
    geographic terms by year. Fit the untreated regression y = F a + B b.
    Find minimum-norm weights l with F_U' l = mean(F_T), using only F.
    Then mean(F_T) a = l' (y_U - B_U b) by the FE normal equations. Thus
    ATT = r_y - r_B b where r_Z = mean(Z_T) - l' Z_U. Append a fresh FE
    cell containing the opposite rows ±(r_y, 1, r_B). Its intercept is zero
    at the optimum. Its two residuals vanish at beta0 = ATT for every b,
    leaving the original untreated estimation of a and b unchanged.
    """
    from scipy import sparse
    from scipy.sparse.linalg import lsqr

    g, units = pd.factorize(df.unit)
    h, _ = pd.factorize(df.archive_time_fe)
    u = df.d.to_numpy() == 0
    assert u.sum() == 14322 and (~u).sum() == 5492
    y = df.y.to_numpy(float)
    row = np.arange(len(df))
    F = sparse.csr_matrix((np.ones(2*len(df)), (np.r_[row, row], np.r_[g, h+len(units)])))
    target = np.asarray(F[~u].mean(axis=0)).ravel()
    l = lsqr(F[u].T, target, atol=1e-14, btol=1e-14, iter_lim=5000)[0]
    assert np.max(np.abs(F[u].T @ l - target)) < 1e-11

    # Same span as the 18 published geography controls. Centering is
    # absorbed by province-year effects, and locality effects absorb the base.
    B = df.groupby("unit").first().loc[units, cfg["baseline_by_time"]].to_numpy(float)
    B = np.linalg.qr((B-B.mean(0))/B.std(0))[0]
    X = np.column_stack([B[g]*(df.time.to_numpy() == t)[:, None] for t in sorted(df.time.unique())[1:]])
    ry = y[~u].mean() - l @ y[u]
    rx = X[~u].mean(0) - l @ X[u]
    cols = dict(y=np.r_[y[u], ry, -ry], w=np.ones(u.sum()+2),
                f0=np.r_[g[u], g.max()+1, g.max()+1],
                f1=np.r_[h[u], h.max()+1, h.max()+1],
                x0=np.r_[np.zeros(u.sum()), 1., -1.])
    cols.update({f"x{j+1}": np.r_[x[u], rx[j], -rx[j]] for j, x in enumerate(X.T)})
    return pd.DataFrame(cols)


def design(i, df, cfg, z):
    if i == 21:
        return landmines(df, cfg)
    controls = []
    fixed = [cfg.get("unit_fe", "unit"), cfg.get("time_fe", "time")]
    if i == 8:
        fixed = []
        for k, base in [("unit", 1), ("time", 1770)]:
            controls.extend((df[k] == u).to_numpy(float) for u in sorted(set(df[k])) if u != base)
    if i == 11:
        patterns = zipped(z, "outputs/expansion_three_papers_2026_10_06/hall_of_mirrors/trajectory_patterns.csv")
        clock = {int(p["pattern_id"]): int(p["cohort_code"]) + 2007 for p in patterns if int(p["cohort_code"])}
        e = (df.time - df.unit.map(clock)).to_numpy()
        df["d"] = np.isin(e, np.arange(6)).astype(float)
        # beta_h = theta + delta_h with sum(delta)=0, so theta is the post mean.
        controls.extend((e == t).astype(float) for t in range(-5, -1))
        controls.extend((e == t).astype(float) - (e == 5) for t in range(5))
    if i == 15:
        df = compress_pharmacies(df)
    if i == 16:
        untreated = df.d.eq(0)
        df["y"] *= 100 / np.average(df.y[untreated], weights=df.weight[untreated])
    if i == 17:
        for k in ("origin", "destination"):
            df[k + "_time"] = pd.MultiIndex.from_frame(df[[k, "time"]]).factorize()[0]
        fixed = ["unit", "origin_time", "destination_time"]
    if i == 20:
        df = credit_changes(df)
        fixed = ["cell"]
    cols = {"y": df.y.to_numpy(float), "w": df.weight.to_numpy(float) if "weight" in df else np.ones(len(df))}
    for j, k in enumerate(fixed):
        cols[f"f{j}"] = pd.factorize(df[k])[0]
    cols["x0"] = df.d.to_numpy(float)
    cols.update({f"x{j+1}": x for j, x in enumerate(controls)})
    return pd.DataFrame(cols)


def reference(i, sid, archived, release, z):
    r = archived.get(sid, {})
    source = r.get("source_location") or ""
    if i in (8, 15):
        r = release[sid]
        source = {8: "Table 6, column 1", 15: "Table 3, column 9"}[i]
    if i == 16:
        r = next(v for v in zipped(z, "outputs/gift_author_2026_10_07/native/native_summary.csv") if v["specification_id"] == sid)
        return float(r["published_scale_estimate"]), "Figure 5(a), pooled infant mortality, OLS row"
    if i == 17:
        r = next(v for v in zipped(z, "outputs/munoz_2026_10_07/native_summary.csv") if v["specification_id"] == sid)
        return float(r["estimate"]), "Figure II, annotation; Fig2.do lines 155–159"
    if i == 19:
        source = "Table 3, panel C, column 1"
    if i == 21:
        # The high-precision archive refit (same units, different numerical
        # tolerance) is separate from the original, looser Stata run.
        np.testing.assert_allclose(float(r["source_published_b"]), float(TARGETS[i][1]))
        return float(r["bjs_estimate"]) * float(r["original_outcome_sd"]), source
    if i in (11, 20):
        return float(r["native_rerun_estimate"]) * float(r["original_outcome_sd"]), source
    point = next(r[k] for k in ("native_coefficient_raw", "native_b_raw", "native_raw_b", "source_native_estimate", "native_b", "source_native_b") if r.get(k))
    printed = next(r[k] for k in ("article_printed_estimate_raw", "published_b_raw", "published_b", "published_estimate", "published_estimate_raw", "source_published_b") if r.get(k))
    np.testing.assert_allclose(float(printed), float(TARGETS[i][1]), atol=1e-12, rtol=1e-12)
    return float(point), source


def check(d):
    # Extraction QA only; these checks are never used as benchmark estimates.
    w = d.w.to_numpy()
    assert np.all(w > 0) and np.isfinite(d.to_numpy()).all()
    a = d[["y", *d.filter(regex="^x").columns]].to_numpy(float, copy=True)
    f = [v.to_numpy() for _, v in d.filter(regex="^f").items()]
    for _ in range(5000):
        err = 0.
        for g in f:
            den = np.bincount(g, weights=w)
            for col in a.T:
                shift = np.bincount(g, weights=w*col) / den
                err = max(err, np.max(abs(shift)))
                col -= shift[g]
        if err < 1e-11:
            break
    else:
        raise ArithmeticError("No convergence in QA absorption")
    a *= np.sqrt(w[:, None])
    coef, _, rank, sing = np.linalg.lstsq(a[:, 1:], a[:, 0], rcond=None)
    assert rank == a.shape[1] - 1
    return coef[0], sing[0] / sing[-1]


def main(output=INPUT, manifest=HERE / "manifest.json"):
    output.mkdir(parents=True, exist_ok=True)
    studies = {int(r["study_id"]): r for r in table(RELEASE / "provenance/studies.csv")}
    spec = {r["specification_id"]: r["source_specification_id"] for r in table(RELEASE / "provenance/specifications.csv")}
    release = {spec[r["specification_id"]]: r for r in table(RELEASE / "results/comparisons.csv") if r["family"] == "baseline"}
    results = []
    with ZipFile(ROOT / "twfe-microdata-replication-private-v1.zip") as z:
        archived = {r["specification_id"]: r for f in (ONHAND, CORPORATE) for r in zipped(z, f)}
        for i, (number, printed, term, formula) in TARGETS.items():
            key = f"S{i:02d}-P{number:03d}"
            row, sid = studies[i], spec[key]
            df, cfg = read_design(z, key)
            assert cfg["source_specification_id"] == sid
            source_n = 121816576 if i == 11 else len(df)
            d = design(i, df, cfg, z)
            ref, location = reference(i, sid, archived, release, z)
            b, cond = check(d)
            print(key, len(d), d.shape[1], f"cond={cond:.2g} beta={b:.12g} archive={ref:.12g} gap={b-ref:.2g}", flush=True)
            np.testing.assert_allclose(b, ref, atol=1e-8, rtol=1e-8, err_msg=key)
            rid = f"hull-{i:02d}"
            d.to_csv(output / f"{rid}.csv", index=False, float_format="%.17g")
            results.append(dict(id=rid, title=row["title"], doi=row["source_url"].removeprefix("https://doi.org/"),
                                authors=row["compact_authors"], year=int(row["publication_year"]),
                                term=term, spec=key + " · " + sid, formula=formula, n=len(d), source_n=source_n,
                                published=printed, reference=ref, source=location + "; Hull archive " + key,
                                notes=NOTES.get(i, "")))
    manifest.write_text(json.dumps(results, indent=2, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
