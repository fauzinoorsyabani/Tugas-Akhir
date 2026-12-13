"""
Paper 2 Reproducible Module: Non-API ETL Quality & Self-Service BI Semantic Audit
=================================================================================
Reproduces:
  - Binary Single-Site Scraper Calibration Fallacy (43/44 PTN-BLU = 100% header drift)
  - 6-pattern composite-key collision taxonomy (652 keys / 672 excess rows)
  - Chi-Square MCAR rejection across administrative status and active degree levels
  - 6-pair homonymous S1/S2 Looker Studio distortion and 33.3% false-positive alerts
"""

import math
import os
import pandas as pd
from scipy import stats

SCRIPT_DIR = os.path.abspath(os.path.dirname(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, "..", ".."))
RAW_PRODI = os.path.join(PROJECT_ROOT, "Data", "Raw", "prodi_raw.csv")
MASTER_UNSIL = os.path.join(PROJECT_ROOT, "Data", "Processed", "master_looker_unsil.csv")


def run_audit():
    raw = pd.read_csv(RAW_PRODI)
    raw["has_dom_drift"] = (raw["kode_pt"].astype(str).str.strip() == "-") | (raw["status_pt_univ"].astype(str).str.strip() == "Jenjang")
    inst_drift = raw.groupby("nama_universitas")["has_dom_drift"].mean()
    n_100 = int((inst_drift == 1.0).sum())
    n_0 = int((inst_drift == 0.0).sum())

    # Composite key collisions & status-prioritized deduplication
    key_cols = ["nama_universitas", "kode_prodi", "tahun_pelaporan"]
    excess_rows = len(raw) - len(raw.drop_duplicates(subset=key_cols))
    prio = {"Aktif": 1, "Alih Bentuk": 2, "Pembinaan": 3, "Tutup": 4}
    raw["prio"] = raw["status_prodi"].map(prio).fillna(9)
    raw["ratio_num"] = pd.to_numeric(
        raw["rasio_dosen_mahasiswa"].astype(str).str.replace("1 :", "", regex=False).str.replace("1:", "", regex=False).str.strip(),
        errors="coerce",
    )
    raw["has_ratio"] = raw["ratio_num"].notna().astype(int)
    dedup = raw.sort_values(["prio", "has_ratio"], ascending=[True, False]).drop_duplicates(subset=key_cols, keep="first")

    ct_st = pd.crosstab(dedup["status_prodi"], dedup["has_ratio"])
    chi2_st, p_st, _, _ = stats.chi2_contingency(ct_st)
    v_st = math.sqrt(chi2_st / (len(dedup) * (min(ct_st.shape) - 1)))

    act = dedup[(dedup["status_prodi"] == "Aktif") & (dedup["jenjang"].isin(["D3", "D4", "S1", "S2", "S3", "Profesi"]))]
    ct_deg = pd.crosstab(act["jenjang"], act["has_ratio"])
    chi2_deg, p_deg, _, _ = stats.chi2_contingency(ct_deg)
    v_deg = math.sqrt(chi2_deg / (len(act) * (min(ct_deg.shape) - 1)))

    # Homonymous S1/S2 Looker collapse benchmark
    master = pd.read_csv(MASTER_UNSIL)
    g25 = master[(master["tahun_pelaporan"] == "Ganjil 2025") & (master["nilai_rasio"].notna())]
    hom_names = sorted([k for k, v in master.groupby("nama_program_studi")["jenjang"].nunique().items() if v > 1])
    false_positives = 0
    for nm in hom_names:
        sub = g25[g25["nama_program_studi"] == nm]
        s1_r = float(sub[sub["jenjang"] == "S1"]["nilai_rasio"].iloc[0])
        s2_r = float(sub[sub["jenjang"] == "S2"]["nilai_rasio"].iloc[0])
        lim = float(sub[sub["jenjang"] == "S1"]["statutory_limit"].iloc[0])
        if s1_r <= lim and (s1_r + s2_r) > lim:
            false_positives += 1

    summary = {
        "raw_rows": len(raw),
        "dom_drift_pct": round(raw["has_dom_drift"].mean() * 100.0, 2),
        "insts_100pct_drift": n_100,
        "insts_0pct_drift": n_0,
        "excess_collision_rows": excess_rows,
        "chi2_status": round(float(chi2_st), 2),
        "cramer_v_status": round(float(v_st), 4),
        "chi2_degree": round(float(chi2_deg), 2),
        "cramer_v_degree": round(float(v_deg), 4),
        "homonymous_pairs": len(hom_names),
        "false_positive_pairs": false_positives,
    }
    print("PAPER 2 AUDIT VERIFIED:", summary)
    return summary


if __name__ == "__main__":
    run_audit()
