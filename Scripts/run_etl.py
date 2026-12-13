"""
Governed Dimensional ETL Pipeline for Higher Education Capacity Business Intelligence
=====================================================================================
Transforms PDDikti institutional extracts into a Kimball Star Schema and a governed
flat analytical table for Google Looker Studio, enforcing:
  - Cross-platform portable paths (Windows & Linux CI compatible)
  - Chronological integer surrogate keys in Dim_Waktu (YYYY{1|2}, Kendall tau = 1.00)
  - Complete referential integrity in Dim_Prodi (0 orphan foreign keys)
  - Composite (Program, Degree) keys preventing homonymous S1/S2 collapse
  - Non-additive weighted institutional ratio computation (SUM(M) / SUM(D))
  - Statutory dual-threshold compliance (1:30 STEM/Health vs. 1:45 Social/Humanities;
    Permenristekdikti No. 2/2016 & No. 51/2018) and prescriptive hiring deficits
  - Automated blocking ETL Data Quality Assertion Suite
"""

import math
import os
import warnings
import numpy as np
import pandas as pd
from scipy.stats import kendalltau

warnings.filterwarnings("ignore")

SCRIPT_DIR = os.path.abspath(os.path.dirname(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, ".."))

PATH_RAW_PRODI = os.path.join(PROJECT_ROOT, "Data", "Processed", "unsil_prodi_fresh.csv")
PATH_RAW_UNIV = os.path.join(PROJECT_ROOT, "Data", "Processed", "unsil_univ_fresh.csv")
PATH_OUT_SCHEMA = os.path.join(PROJECT_ROOT, "Data", "Star_Schema")
PATH_OUT_MASTER = os.path.join(PROJECT_ROOT, "Data", "Processed", "master_looker_unsil.csv")
os.makedirs(PATH_OUT_SCHEMA, exist_ok=True)

PERIOD_META = {
    "Ganjil 2023": (20231, "2023/24 Odd", 1),
    "Genap 2023":  (20232, "2023/24 Even", 2),
    "Ganjil 2024": (20241, "2024/25 Odd", 3),
    "Genap 2024":  (20242, "2024/25 Even", 4),
    "Ganjil 2025": (20251, "2025/26 Odd", 5),
}

# Mapping: Indonesian program name -> (Faculty, Cluster_ID, Discipline_EN, Program_Name_EN)
PROGRAM_TAXONOMY = {
    "Agribisnis": ("Faperta", "Sains", "STEM", "Agribusiness"),
    "Agroteknologi": ("Faperta", "Sains", "STEM", "Agrotechnology"),
    "Akuntansi": ("FEB", "Sosial", "Social/Humanities", "Accounting"),
    "Ekonomi Pembangunan": ("FEB", "Sosial", "Social/Humanities", "Development Economics"),
    "Ekonomi Syari'ah": ("FEB", "Sosial", "Social/Humanities", "Islamic Economics"),
    "Gizi": ("FIK", "Sains", "STEM", "Nutrition"),
    "Hukum Bisnis": ("FEB", "Sosial", "Social/Humanities", "Business Law"),
    "Ilmu Manajemen": ("FEB", "Sosial", "Social/Humanities", "Management Science"),
    "Ilmu Pertanian": ("Faperta", "Sains", "STEM", "Agricultural Science"),
    "Ilmu Politik": ("FISIP", "Sosial", "Social/Humanities", "Political Science"),
    "Informatika": ("FT", "Sains", "STEM", "Informatics"),
    "Kesehatan Masyarakat": ("FIK", "Sains", "STEM", "Public Health"),
    "Manajemen": ("FEB", "Sosial", "Social/Humanities", "Management"),
    "Manajemen Mutu Halal": ("FEB", "Sosial", "Social/Humanities", "Halal Quality Management"),
    "Pendidikan": ("FKIP", "Sosial", "Social/Humanities", "Education"),
    "Pendidikan Bahasa Indonesia": ("FKIP", "Sosial", "Social/Humanities", "Indonesian Language Ed."),
    "Pendidikan Bahasa Inggris": ("FKIP", "Sosial", "Social/Humanities", "English Language Ed."),
    "Pendidikan Biologi": ("FKIP", "Sains", "STEM", "Biology Education"),
    "Pendidikan Ekonomi": ("FKIP", "Sosial", "Social/Humanities", "Economics Education"),
    "Pendidikan Fisika": ("FKIP", "Sains", "STEM", "Physics Education"),
    "Pendidikan Geografi": ("FKIP", "Sosial", "Social/Humanities", "Geography Education"),
    "Pendidikan Ilmu Pengetahuan Alam": ("FKIP", "Sains", "STEM", "Natural Science Ed."),
    "Pendidikan Jasmani": ("FKIP", "Sosial", "Social/Humanities", "Physical Education"),
    "Pendidikan Kependudukan & Lingkungan Hidup": ("FKIP", "Sosial", "Social/Humanities", "Population & Env. Ed."),
    "Pendidikan Masyarakat": ("FKIP", "Sosial", "Social/Humanities", "Community Education"),
    "Pendidikan Matematika": ("FKIP", "Sains", "STEM", "Mathematics Education"),
    "Pendidikan Profesi Guru": ("FKIP", "Sosial", "Social/Humanities", "Teacher Prof. Ed. (PPG)"),
    "Pendidikan Sejarah": ("FKIP", "Sosial", "Social/Humanities", "History Education"),
    "Perbankan dan Keuangan": ("FEB", "Sosial", "Social/Humanities", "Banking & Finance"),
    "Perbankan dan Keuangan Digital": ("FEB", "Sosial", "Social/Humanities", "Digital Banking & Finance"),
    "Sains Data": ("FT", "Sains", "STEM", "Data Science"),
    "Sistem Informasi": ("FT", "Sains", "STEM", "Information Systems"),
    "Teknik Elektro": ("FT", "Sains", "STEM", "Electrical Engineering"),
    "Teknik Sipil": ("FT", "Sains", "STEM", "Civil Engineering"),
    "Teknologi Pangan dan Hasil Pertanian": ("Faperta", "Sains", "STEM", "Food & Agri. Technology"),
}


def parse_ratio(val):
    try:
        if pd.isna(val):
            return np.nan
        parts = str(val).split(":")
        return float(parts[1].strip()) if len(parts) == 2 else np.nan
    except Exception:
        return np.nan


def compute_min_hires(row):
    r = row["nilai_rasio"]
    lim = row["statutory_limit"]
    m = row["jumlah_mahasiswa"]
    d = row["jumlah_dosen_penghitung_rasio"]
    if pd.isna(r) or pd.isna(m) or pd.isna(d) or d <= 0 or r <= lim:
        return 0
    return int(max(0, math.ceil(m / lim) - int(d)))


def run_etl():
    print("=" * 68)
    print("STAGE 1: EXTRACT (Portable Path Governance)")
    print("=" * 68)
    df_prodi_raw = pd.read_csv(PATH_RAW_PRODI)
    df_univ_raw = pd.read_csv(PATH_RAW_UNIV) if os.path.exists(PATH_RAW_UNIV) else pd.DataFrame()
    print(f"Loaded program rows : {len(df_prodi_raw)} | University rows: {len(df_univ_raw)}")

    print("\n" + "=" * 68)
    print("STAGE 2: TRANSFORM & STATUTORY ENRICHMENT")
    print("=" * 68)
    df = df_prodi_raw.copy()
    df = df[df["nama_universitas"].str.contains("Siliwangi", case=False, na=False)].copy()
    df = df.dropna(subset=["kode_prodi", "tahun_pelaporan", "rasio_dosen_mahasiswa"]).copy()
    df["kode_prodi"] = df["kode_prodi"].astype(str).str.strip()

    # Parse period and assign chronological surrogate keys (YYYY{1|2})
    df[["semester", "tahun"]] = df["tahun_pelaporan"].str.split(" ", n=1, expand=True)
    df["tahun"] = df["tahun"].astype(int)
    df["id_waktu_sort"] = df["tahun_pelaporan"].map(lambda p: PERIOD_META[p][0])
    df["period_en"] = df["tahun_pelaporan"].map(lambda p: PERIOD_META[p][1])
    df["chrono_rank"] = df["tahun_pelaporan"].map(lambda p: PERIOD_META[p][2])

    # Numeric conversions
    num_cols = [
        "jumlah_dosen_penghitung_rasio", "dosen_tetap",
        "dosen_tidak_tetap", "total_dosen", "jumlah_mahasiswa",
    ]
    for col in num_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df["nilai_rasio"] = df["rasio_dosen_mahasiswa"].apply(parse_ratio)

    # Standardize verified institutional header attributes
    df["nama_universitas"] = "Universitas Siliwangi"
    df["status_pt_univ"] = "PTN-BLU"
    df["akreditasi_pt_univ"] = "Unggul"
    df["kode_pt"] = "002008"

    # Enrich taxonomy, English names, composite keys, and dual statutory limits
    tax = df["nama_program_studi"].map(
        lambda x: PROGRAM_TAXONOMY.get(x, ("Other", "Sosial", "Social/Humanities", x))
    )
    df["fakultas"] = [t[0] for t in tax]
    df["rumpun_ilmu"] = [t[1] for t in tax]
    df["discipline_en"] = [t[2] for t in tax]
    df["program_name_en"] = [t[3] for t in tax]
    df["prodi_jenjang"] = df["nama_program_studi"] + " (" + df["jenjang"] + ")"
    df["prodi_jenjang_en"] = df["program_name_en"] + " (" + df["jenjang"] + ")"
    df["statutory_limit"] = np.where(df["rumpun_ilmu"] == "Sains", 30.0, 45.0)
    df["is_violating"] = (df["nilai_rasio"].notna()) & (df["nilai_rasio"] > df["statutory_limit"])
    df["min_lecturers_needed"] = df.apply(compute_min_hires, axis=1)

    # Sort deterministically chronologically
    df = df.sort_values(["id_waktu_sort", "kode_prodi"]).reset_index(drop=True)
    print(f"Transformed rows    : {len(df)} | Unique (program, degree): {df['kode_prodi'].nunique()}")
    print(f"Valid ratio rows    : {df['nilai_rasio'].notna().sum()} | Null/inactive rows: {df['nilai_rasio'].isna().sum()}")

    print("\n" + "=" * 68)
    print("STAGE 3: LOAD GOVERNED KIMBALL STAR SCHEMA")
    print("=" * 68)

    # 1. Dim_Waktu (Strictly chronological surrogate IDs: 20231..20251)
    dim_waktu = (
        df[["id_waktu_sort", "tahun_pelaporan", "period_en", "semester", "tahun", "chrono_rank"]]
        .drop_duplicates()
        .sort_values("id_waktu_sort")
        .reset_index(drop=True)
        .rename(columns={"id_waktu_sort": "id_waktu"})
    )

    # 2. Dim_Universitas
    dim_univ = pd.DataFrame([{
        "id_universitas": "002008",
        "nama_universitas": "Universitas Siliwangi",
        "kota": "Kota Tasikmalaya",
        "provinsi": "Prov. Jawa Barat",
        "status_pt": "PTN-BLU",
        "akreditasi_institusi": "Unggul",
    }])

    # 3. Dim_Prodi (Built across ALL periods keeping latest attribute snapshot -> 0 orphan FKs!)
    dim_prodi = (
        df.sort_values("id_waktu_sort")
        .drop_duplicates(subset=["kode_prodi"], keep="last")[
            [
                "kode_prodi", "nama_program_studi", "program_name_en", "jenjang",
                "prodi_jenjang", "prodi_jenjang_en", "fakultas", "rumpun_ilmu",
                "discipline_en", "statutory_limit", "status_prodi", "akreditasi_prodi",
            ]
        ]
        .sort_values(["nama_program_studi", "jenjang"])
        .reset_index(drop=True)
        .rename(columns={"kode_prodi": "id_prodi"})
    )

    # 4. Fact_Kapasitas_Pendidikan (Periodic snapshot fact table)
    fact_table = df[[
        "kode_pt", "kode_prodi", "id_waktu_sort",
        "jumlah_dosen_penghitung_rasio", "dosen_tetap", "dosen_tidak_tetap", "total_dosen",
        "jumlah_mahasiswa", "rasio_dosen_mahasiswa", "nilai_rasio",
        "statutory_limit", "is_violating", "min_lecturers_needed",
    ]].rename(columns={
        "kode_pt": "id_universitas",
        "kode_prodi": "id_prodi",
        "id_waktu_sort": "id_waktu",
    }).reset_index(drop=True)

    # 5. Governed Master Flat Table for Google Looker Studio (preserves legacy column order + appends governed keys)
    master = df[[
        "tahun_pelaporan", "semester", "tahun",
        "nama_program_studi", "jenjang", "status_prodi", "akreditasi_prodi",
        "nama_universitas", "jumlah_mahasiswa", "jumlah_dosen_penghitung_rasio",
        "dosen_tetap", "dosen_tidak_tetap", "total_dosen", "rasio_dosen_mahasiswa", "nilai_rasio",
    ]].copy()
    master["kota"] = "Kota Tasikmalaya"
    master["provinsi"] = "Prov. Jawa Barat"
    master["kode_pt"] = "002008"
    master["fakultas"] = df["fakultas"]
    master["rumpun_ilmu"] = df["rumpun_ilmu"]
    # Governed BI semantic-layer remediation fields (appended cleanly at end)
    master["kode_prodi"] = df["kode_prodi"]
    master["id_waktu_sort"] = df["id_waktu_sort"]
    master["period_en"] = df["period_en"]
    master["program_name_en"] = df["program_name_en"]
    master["discipline_en"] = df["discipline_en"]
    master["prodi_jenjang"] = df["prodi_jenjang"]
    master["prodi_jenjang_en"] = df["prodi_jenjang_en"]
    master["statutory_limit"] = df["statutory_limit"]
    master["is_violating"] = df["is_violating"]
    master["min_lecturers_needed"] = df["min_lecturers_needed"]
    master = master.sort_values(["id_waktu_sort", "prodi_jenjang"]).reset_index(drop=True)

    # =========================================================================
    # STAGE 4: BLOCKING AUTOMATED ETL DATA QUALITY ASSERTION SUITE
    # =========================================================================
    print("\n" + "=" * 68)
    print("STAGE 4: AUTOMATED ETL DATA QUALITY ASSERTION SUITE")
    print("=" * 68)

    # Assert 1: Composite grain uniqueness in Fact table
    assert len(fact_table) == fact_table.drop_duplicates(subset=["id_universitas", "id_prodi", "id_waktu"]).shape[0], \
        "FAIL Assert_1: Duplicate composite keys in Fact table!"
    print("[PASS] Assert_1: Composite key (id_universitas, id_prodi, id_waktu) 100% unique.")

    # Assert 2: Referential Integrity (0 orphan FKs in Dim_Prodi & Dim_Waktu)
    orphan_prodi = set(fact_table["id_prodi"]) - set(dim_prodi["id_prodi"])
    orphan_waktu = set(fact_table["id_waktu"]) - set(dim_waktu["id_waktu"])
    assert len(orphan_prodi) == 0, f"FAIL Assert_2: Orphan FK in Dim_Prodi: {orphan_prodi}"
    assert len(orphan_waktu) == 0, f"FAIL Assert_2: Orphan FK in Dim_Waktu: {orphan_waktu}"
    print(f"[PASS] Assert_2: Referential integrity 100% ({len(dim_prodi)}/{fact_table['id_prodi'].nunique()} Dim_Prodi PKs; 0 orphans).")

    # Assert 3: Chronological Monotonicity (Kendall tau == 1.0000)
    tau, _ = kendalltau(dim_waktu["id_waktu"], dim_waktu["chrono_rank"])
    assert abs(tau - 1.0) < 1e-9, f"FAIL Assert_3: Dim_Waktu Kendall tau = {tau:.4f} != 1.0"
    print(f"[PASS] Assert_3: Dim_Waktu chronological monotonicity verified (Kendall tau = {tau:.4f}).")

    # Assert 4: Formula Parity on all valid ratio rows
    valid_rows = fact_table[fact_table["nilai_rasio"].notna() & (fact_table["jumlah_dosen_penghitung_rasio"] > 0)]
    max_diff = (valid_rows["nilai_rasio"] - valid_rows["jumlah_mahasiswa"] / valid_rows["jumlah_dosen_penghitung_rasio"]).abs().max()
    assert max_diff <= 0.01, f"FAIL Assert_4: Arithmetic parity breach ({max_diff:.4f})"
    print(f"[PASS] Assert_4: Formula parity verified across {len(valid_rows)} rows (max |r - M/D| = {max_diff:.4f}).")

    # Assert 5: Homonymous Entity Grain Isolation (41 composite pairs vs 35 bare names)
    n_comp = master["prodi_jenjang"].nunique()
    n_pk = dim_prodi["id_prodi"].nunique()
    assert n_comp == n_pk, f"FAIL Assert_5: Composite entity mismatch ({n_comp} vs {n_pk})"
    print(f"[PASS] Assert_5: Composite entity grain Prodi_Jenjang isolates all {n_comp} programs (prevents S1/S2 collapse).")

    # Assert 6: Headcount conservation (no student records lost in ETL)
    raw_mhs = pd.to_numeric(
        df_prodi_raw[df_prodi_raw["nama_universitas"].str.contains("Siliwangi", case=False, na=False)]["jumlah_mahasiswa"],
        errors="coerce",
    ).sum()
    etl_mhs = fact_table["jumlah_mahasiswa"].sum()
    assert raw_mhs == etl_mhs, f"FAIL Assert_6: Student headcount drift ({raw_mhs} vs {etl_mhs})"
    print(f"[PASS] Assert_6: Student headcount 100% conserved ({int(etl_mhs):,} cumulative snapshot rows).")

    # Persist validated artifacts
    dim_waktu.to_csv(os.path.join(PATH_OUT_SCHEMA, "Dim_Waktu.csv"), index=False)
    dim_univ.to_csv(os.path.join(PATH_OUT_SCHEMA, "Dim_Universitas.csv"), index=False)
    dim_prodi.to_csv(os.path.join(PATH_OUT_SCHEMA, "Dim_Prodi.csv"), index=False)
    fact_table.to_csv(os.path.join(PATH_OUT_SCHEMA, "Fact_Kapasitas_Pendidikan.csv"), index=False)
    master.to_csv(PATH_OUT_MASTER, index=False)

    # Print Executive Governance Summary (Non-Additive Weighted Ratio & Dual-Threshold Prescriptive Output)
    print("\n" + "=" * 68)
    print("EXECUTIVE CAPACITY SUMMARY (NON-ADDITIVE WEIGHTED RATIO)")
    print("=" * 68)
    valid_m = master[master["nilai_rasio"].notna()].copy()
    trend = valid_m.groupby(["id_waktu_sort", "period_en"]).agg(
        programs=("prodi_jenjang", "nunique"),
        students=("jumlah_mahasiswa", "sum"),
        ratio_lecturers=("jumlah_dosen_penghitung_rasio", "sum"),
        unweighted_mean=("nilai_rasio", "mean"),
        dual_violations=("is_violating", "sum"),
        min_hires=("min_lecturers_needed", "sum"),
    ).reset_index()
    trend["weighted_ratio"] = (trend["students"] / trend["ratio_lecturers"]).round(2)
    trend["unweighted_mean"] = trend["unweighted_mean"].round(2)
    print(trend[["period_en", "programs", "students", "ratio_lecturers", "weighted_ratio", "unweighted_mean", "dual_violations", "min_hires"]].to_string(index=False))

    g25_v = valid_m[(valid_m["id_waktu_sort"] == 20251) & (valid_m["is_violating"])].sort_values("min_lecturers_needed", ascending=False)
    print(f"\nActive Dual-Threshold Violations in 2025/26 Odd: {len(g25_v)} programs | Minimum Total Hires: +{int(g25_v['min_lecturers_needed'].sum())}")
    print(g25_v[["prodi_jenjang_en", "fakultas", "discipline_en", "statutory_limit", "nilai_rasio", "min_lecturers_needed"]].to_string(index=False))
    print("\nETL COMPLETED SUCCESSFULLY - ALL 6 BLOCKING ASSERTIONS PASSED.")


if __name__ == "__main__":
    run_etl()
