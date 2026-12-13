"""
Portable Raw Corpus Health & Schema Diagnostic CLI
==================================================
Inspects Data/Raw/prodi_raw.csv and reports row count, institution count,
header DOM-drift incidence, and null ratio count without side effects.
"""

import os
import pandas as pd

SCRIPT_DIR = os.path.abspath(os.path.dirname(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, "..", ".."))
RAW_PRODI_PATH = os.path.join(PROJECT_ROOT, "Data", "Raw", "prodi_raw.csv")


def run_check():
    df = pd.read_csv(RAW_PRODI_PATH)
    dom_drift = ((df["kode_pt"].astype(str).str.strip() == "-") | (df["status_pt_univ"].astype(str).str.strip() == "Jenjang")).mean() * 100.0
    dash_ratio = (df["rasio_dosen_mahasiswa"].astype(str).str.strip() == "-").sum()
    print(f"Raw file         : {RAW_PRODI_PATH}")
    print(f"Rows x Columns   : {df.shape[0]:,} x {df.shape[1]}")
    print(f"Institutions     : {df['nama_universitas'].nunique()}")
    print(f"DOM header drift : {dom_drift:.2f}%")
    print(f"Dash '-' ratios  : {dash_ratio:,} ({dash_ratio / len(df) * 100:.2f}%)")
    print("\nColumn dtypes:")
    print(df.dtypes.to_string())


if __name__ == "__main__":
    run_check()
