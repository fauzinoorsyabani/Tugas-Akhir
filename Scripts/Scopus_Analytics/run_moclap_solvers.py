"""
Paper 3 Reproducible Module: Exact MOCLAP Optimization Solvers
==============================================================
Benchmarks five constrained lecturer-allocation algorithms across:
  (1) 41 active non-PPG dual-threshold violating programs across 14 PTN-BLU
      universities (37,846 affected students; B = 10..263)
  (2) 7 active UNSIL violating programs with 5-semester VPI (6,844 students; B = 3..21)
"""

import json
import math
import os
import time
import pandas as pd

SCRIPT_DIR = os.path.abspath(os.path.dirname(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, "..", ".."))
RAW_PRODI = os.path.join(PROJECT_ROOT, "Data", "Raw", "prodi_raw.csv")
MASTER_UNSIL = os.path.join(PROJECT_ROOT, "Data", "Processed", "master_looker_unsil.csv")

STEM_KWS = [
    "teknik ", "informatika", "sistem informasi", "kesehatan masyarakat",
    "ilmu kesehatan masyarakat", "manajemen informasi kesehatan",
    "manajemen informatika", "teknologi rekayasa", "profesi dokter",
    "arsitektur", "peternakan", "agroekoteknologi",
]


def classify_statutory_cluster(prog_name):
    pl = str(prog_name).lower().strip()
    if pl.startswith("pendidikan "):
        return "Social", 45.0
    for kw in STEM_KWS:
        if kw in pl:
            return "STEM", 30.0
    return "Social", 45.0


def load_national_violating_items():
    raw = pd.read_csv(RAW_PRODI)
    prio = {"Aktif": 1, "Alih Bentuk": 2, "Pembinaan": 3, "Tutup": 4}
    raw["prio"] = raw["status_prodi"].map(prio).fillna(9)
    raw["ratio_num"] = pd.to_numeric(
        raw["rasio_dosen_mahasiswa"].astype(str).str.replace("1 :", "", regex=False).str.replace("1:", "", regex=False).str.strip(),
        errors="coerce",
    )
    raw["has_ratio"] = raw["ratio_num"].notna().astype(int)
    dedup = raw.sort_values(["prio", "has_ratio"], ascending=[True, False]).drop_duplicates(
        subset=["nama_universitas", "kode_prodi", "tahun_pelaporan"], keep="first"
    ).copy()
    dedup["mhs_num"] = pd.to_numeric(dedup["jumlah_mahasiswa"], errors="coerce")
    dedup["dsn_num"] = pd.to_numeric(dedup["jumlah_dosen_penghitung_rasio"], errors="coerce")
    g25 = dedup[(dedup["status_prodi"] == "Aktif") & (dedup["ratio_num"].notna()) & (dedup["dsn_num"] > 0) & (dedup["tahun_pelaporan"] == "Ganjil 2025")].copy()
    g25["is_ppg"] = g25["nama_program_studi"].str.contains("Profesi Guru", case=False, na=False)
    cl = g25["nama_program_studi"].apply(classify_statutory_cluster)
    g25["cluster"] = [x[0] for x in cl]
    g25["tau"] = [x[1] for x in cl]
    viols = g25[(g25["ratio_num"] > g25["tau"]) & (~g25["is_ppg"])]

    items = []
    for _, r in viols.iterrows():
        M, D, tau = int(r["mhs_num"]), int(r["dsn_num"]), float(r["tau"])
        items.append({
            "inst": r["nama_universitas"], "prog": f"{r['nama_program_studi']} ({r['jenjang']})",
            "cluster": r["cluster"], "M": M, "D": D, "tau": tau, "ratio": M / D,
            "rel_excess": (M / D - tau) / tau, "need": max(0, math.ceil(M / tau) - D),
            "visible_single45": (M / D) > 45.0, "vpi": 1.0,
        })
    return items


def load_unsil_violating_items():
    df = pd.read_csv(MASTER_UNSIL)
    valid = df[df["nilai_rasio"].notna()].copy()
    vpi_map = valid.groupby("prodi_jenjang")["is_violating"].mean().to_dict()
    g25 = valid[(valid["id_waktu_sort"] == 20251) & (valid["is_violating"])]
    items = []
    for _, r in g25.iterrows():
        M, D, tau = int(r["jumlah_mahasiswa"]), int(r["jumlah_dosen_penghitung_rasio"]), float(r["statutory_limit"])
        items.append({
            "inst": "Universitas Siliwangi", "prog": r["prodi_jenjang_en"],
            "cluster": "STEM" if r["discipline_en"] == "STEM" else "Social",
            "M": M, "D": D, "tau": tau, "ratio": M / D, "rel_excess": (M / D - tau) / tau,
            "need": int(r["min_lecturers_needed"]), "visible_single45": (M / D) > 45.0,
            "vpi": float(vpi_map.get(r["prodi_jenjang"], 0.0)),
        })
    return items


def evaluate_allocation(items, alloc):
    tot_before = sum(max(0.0, (it["M"] / it["D"] - it["tau"]) / it["tau"]) for it in items)
    tot_after = cleared = students = chronic = 0
    for it, x in zip(items, alloc):
        r_new = it["M"] / (it["D"] + x)
        if r_new <= it["tau"] + 1e-9:
            cleared += 1
            students += it["M"]
            if it["vpi"] >= 0.99:
                chronic += 1
        tot_after += max(0.0, (r_new - it["tau"]) / it["tau"])
    return {
        "cleared": cleared,
        "cleared_pct": round(cleared / len(items) * 100.0, 1),
        "students_cleared": students,
        "students_cleared_pct": round(students / sum(it["M"] for it in items) * 100.0, 1),
        "overload_red_pct": round((1.0 - tot_after / tot_before) * 100.0, 2) if tot_before > 0 else 100.0,
        "chronic_cleared": chronic,
    }


def _spend_residual(items, vec, B):
    rem = B - sum(vec)
    while rem > 0:
        cands = [i for i, it in enumerate(items) if vec[i] < it["need"]]
        if not cands:
            break
        best_i = max(cands, key=lambda i: items[i]["M"] / ((items[i]["D"] + vec[i]) * items[i]["tau"]) - items[i]["M"] / ((items[i]["D"] + vec[i] + 1) * items[i]["tau"]))
        vec[best_i] += 1
        rem -= 1
    return vec


def solve_dp_max_compliance(items, B):
    t0 = time.perf_counter()
    dp = [(-1, -1, []) for _ in range(B + 1)]
    dp[0] = (0, 0, [0] * len(items))
    for i, it in enumerate(items):
        c = it["need"]
        for b in range(B, c - 1, -1):
            if dp[b - c][0] >= 0:
                cand = (dp[b - c][0] + 1, dp[b - c][1] + it["M"])
                if cand > (dp[b][0], dp[b][1]):
                    v = dp[b - c][2].copy()
                    v[i] = c
                    dp[b] = (cand[0], cand[1], v)
    best_b = max(range(B + 1), key=lambda b: (dp[b][0], dp[b][1]))
    vec = _spend_residual(items, dp[best_b][2].copy(), B)
    res = evaluate_allocation(items, vec)
    res["runtime_ms"] = round((time.perf_counter() - t0) * 1000, 3)
    return res


def solve_dp_max_students(items, B):
    t0 = time.perf_counter()
    dp = [(-1, -1, []) for _ in range(B + 1)]
    dp[0] = (0, 0, [0] * len(items))
    for i, it in enumerate(items):
        c = it["need"]
        for b in range(B, c - 1, -1):
            if dp[b - c][0] >= 0:
                cand = (dp[b - c][0] + it["M"], dp[b - c][1] + 1)
                if cand > (dp[b][0], dp[b][1]):
                    v = dp[b - c][2].copy()
                    v[i] = c
                    dp[b] = (cand[0], cand[1], v)
    best_b = max(range(B + 1), key=lambda b: (dp[b][0], dp[b][1]))
    vec = _spend_residual(items, dp[best_b][2].copy(), B)
    res = evaluate_allocation(items, vec)
    res["runtime_ms"] = round((time.perf_counter() - t0) * 1000, 3)
    return res


def solve_convex_min_overload(items, B):
    t0 = time.perf_counter()
    vec = [0] * len(items)
    for _ in range(B):
        best_i, best_g = -1, -1.0
        for i, it in enumerate(items):
            if vec[i] >= it["need"]:
                continue
            r0, r1 = it["M"] / (it["D"] + vec[i]), it["M"] / (it["D"] + vec[i] + 1)
            g = (max(0.0, r0 - it["tau"]) - max(0.0, r1 - it["tau"])) / it["tau"]
            if g > best_g:
                best_g, best_i = g, i
        if best_i == -1:
            break
        vec[best_i] += 1
    res = evaluate_allocation(items, vec)
    res["runtime_ms"] = round((time.perf_counter() - t0) * 1000, 3)
    return res


def solve_baseline_single45(items, B):
    vis = sorted([i for i, it in enumerate(items) if it["visible_single45"]], key=lambda i: -items[i]["ratio"])
    vec, rem = [0] * len(items), B
    for i in vis:
        need45 = max(0, math.ceil(items[i]["M"] / 45.0) - items[i]["D"])
        g = min(rem, need45)
        vec[i] = g
        rem -= g
    return evaluate_allocation(items, vec)


def main():
    nat = load_national_violating_items()
    unsil = load_unsil_violating_items()
    print(f"National MOCLAP: {len(nat)} violating programs | {sum(x['M'] for x in nat):,} students | Total min hires = {sum(x['need'] for x in nat)}")
    print(f"  B=100 DP-MaxCompliance  :", solve_dp_max_compliance(nat, 100))
    print(f"  B=100 DP-MaxStudents    :", solve_dp_max_students(nat, 100))
    print(f"  B=100 Convex-MinOverload:", solve_convex_min_overload(nat, 100))
    print(f"  B=263 Baseline-Single45 :", solve_baseline_single45(nat, 263))
    print(f"\nUNSIL MOCLAP: {len(unsil)} violating programs | {sum(x['M'] for x in unsil):,} students | Total min hires = {sum(x['need'] for x in unsil)}")
    print(f"  B=8   DP-MaxCompliance  :", solve_dp_max_compliance(unsil, 8))
    print(f"  B=8   Convex-MinOverload:", solve_convex_min_overload(unsil, 8))


if __name__ == "__main__":
    main()
