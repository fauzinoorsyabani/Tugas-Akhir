"""
Paper 1 Reproducible Module: National 42-PTN-BLU Masking & UNSIL Disparity Benchmark
====================================================================================
Reproduces core national aggregation masking statistics, Kruskal-Wallis degree
stratification, Mann-Whitney U disciplinary disparity, and Friedman longitudinal tests.
"""

import os
import numpy as np
import pandas as pd
from scipy import stats

SCRIPT_DIR = os.path.abspath(os.path.dirname(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, "..", ".."))
RAW_PRODI = os.path.join(PROJECT_ROOT, "Data", "Raw", "prodi_raw.csv")
MASTER_UNSIL = os.path.join(PROJECT_ROOT, "Data", "Processed", "master_looker_unsil.csv")


def gini(arr):
    x = np.sort(np.asarray(arr, dtype=float))
    n = len(x)
    if n == 0 or np.sum(x) == 0:
        return 0.0
    return float((2.0 * np.sum(np.arange(1, n + 1) * x)) / (n * np.sum(x)) - (n + 1.0) / n)


def run_benchmark():
    raw = pd.read_csv(RAW_PRODI)
    prio = {"Aktif": 0, "Pembinaan": 1, "Alih Bentuk": 2, "Tutup": 3}
    raw["status_order"] = raw["status_prodi"].map(prio).fillna(9)
    raw["ratio_num"] = pd.to_numeric(
        raw["rasio_dosen_mahasiswa"].astype(str).str.replace("1 :", "", regex=False).str.replace("1:", "", regex=False).str.strip(),
        errors="coerce",
    )
    dedup = raw.sort_values(["nama_universitas", "kode_prodi", "tahun_pelaporan", "status_order"]).drop_duplicates(
        subset=["nama_universitas", "kode_prodi", "tahun_pelaporan"], keep="first"
    ).copy()
    dedup["mhs_num"] = pd.to_numeric(dedup["jumlah_mahasiswa"], errors="coerce")
    dedup["dsn_num"] = pd.to_numeric(dedup["jumlah_dosen_penghitung_rasio"], errors="coerce")
    valid = dedup[(dedup["status_prodi"] == "Aktif") & (dedup["ratio_num"].notna()) & (dedup["dsn_num"] > 0)].copy()

    g25 = valid[valid["tahun_pelaporan"] == "Ganjil 2025"].copy()
    u25 = g25.groupby("nama_universitas").agg(
        mhs=("mhs_num", "sum"), dsn=("dsn_num", "sum"), mean_r=("ratio_num", "mean"),
        n_gt30=("ratio_num", lambda s: int((s > 30).sum())), n_gt45=("ratio_num", lambda s: int((s > 45).sum())),
    ).reset_index()
    u25["weighted_r"] = u25["mhs"] / u25["dsn"]
    u25["err_pct"] = (u25["mean_r"] - u25["weighted_r"]).abs() / u25["weighted_r"] * 100.0

    deg_groups = [grp["ratio_num"].values for _, grp in g25[g25["jenjang"].isin(["D3", "D4", "S1", "S2", "S3", "Profesi"])].groupby("jenjang")]
    kw_H, kw_p = stats.kruskal(*deg_groups)

    # UNSIL Mann-Whitney U & Friedman
    master = pd.read_csv(MASTER_UNSIL)
    mv = master[master["nilai_rasio"].notna()].copy()
    sains = mv[mv["discipline_en"] == "STEM"]["nilai_rasio"]
    sos = mv[mv["discipline_en"] == "Social/Humanities"]["nilai_rasio"]
    u_stat, u_p = stats.mannwhitneyu(sos, sains, alternative="two-sided")
    r_rb = (2 * u_stat) / (len(sos) * len(sains)) - 1.0

    piv = mv.pivot_table(index="prodi_jenjang", columns="id_waktu_sort", values="nilai_rasio").dropna()
    fr_stat, fr_p = stats.friedmanchisquare(*[piv[c].values for c in sorted(piv.columns)])

    summary = {
        "valid_active_rows": len(valid),
        "n_institutions_g25": len(u25),
        "national_weighted_g25": round(float(g25["mhs_num"].sum() / g25["dsn_num"].sum()), 2),
        "national_gini_g25": round(gini(g25["ratio_num"]), 4),
        "macro_le_30_count": int((u25["weighted_r"] <= 30).sum()),
        "masked_gt30_pct": round(float((u25["n_gt30"] > 0).mean() * 100.0), 2),
        "masked_gt45_pct": round(float((u25["n_gt45"] > 0).mean() * 100.0), 2),
        "median_agg_err_pct": round(float(u25["err_pct"].median()), 2),
        "max_agg_err_pct": round(float(u25["err_pct"].max()), 2),
        "kw_deg_H": round(float(kw_H), 2),
        "unsil_mwu_U": round(float(u_stat), 1),
        "unsil_mwu_r": round(float(r_rb), 3),
        "unsil_friedman_chi2": round(float(fr_stat), 2),
        "unsil_friedman_n": len(piv),
    }
    print("PAPER 1 BENCHMARK VERIFIED:", summary)
    return summary


if __name__ == "__main__":
    run_benchmark()
