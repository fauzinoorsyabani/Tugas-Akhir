"""
Non-Destructive Multi-Institutional Raw Merge & Header Sanitization Utility
===========================================================================
Merges the 44-institution national PTN-BLU raw scrape (Data/Raw/prodi_raw.csv)
with the refreshed Universitas Siliwangi extract (Data/Processed/unsil_prodi_fresh.csv)
into a clean derived file (Data/Processed/prodi_merged_clean.csv) WITHOUT
mutating immutable raw staging files.
"""

import os
import pandas as pd

SCRIPT_DIR = os.path.abspath(os.path.dirname(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, "..", ".."))

RAW_PRODI_PATH = os.path.join(PROJECT_ROOT, "Data", "Raw", "prodi_raw.csv")
UNSIL_FRESH_PATH = os.path.join(PROJECT_ROOT, "Data", "Processed", "unsil_prodi_fresh.csv")
OUT_MERGED_PATH = os.path.join(PROJECT_ROOT, "Data", "Processed", "prodi_merged_clean.csv")


def merge_and_clean():
    if not os.path.exists(RAW_PRODI_PATH) or not os.path.exists(UNSIL_FRESH_PATH):
        raise FileNotFoundError("Required raw/fresh CSV inputs not found in Data/Raw or Data/Processed.")

    df_nat = pd.read_csv(RAW_PRODI_PATH)
    df_nat_other = df_nat[~df_nat["nama_universitas"].str.contains("Siliwangi", case=False, na=False)].copy()

    df_unsil = pd.read_csv(UNSIL_FRESH_PATH)
    df_unsil["nama_universitas"] = "Universitas Siliwangi"
    df_unsil["kode_pt"] = "002008"
    df_unsil["status_pt_univ"] = "PTN-BLU"
    df_unsil["akreditasi_pt_univ"] = "Unggul"

    shared_cols = [c for c in df_nat.columns if c in df_unsil.columns]
    merged = pd.concat([df_nat_other[shared_cols], df_unsil[shared_cols]], ignore_index=True)
    merged = merged.sort_values(["nama_universitas", "tahun_pelaporan", "nama_program_studi"]).reset_index(drop=True)

    os.makedirs(os.path.dirname(OUT_MERGED_PATH), exist_ok=True)
    merged.to_csv(OUT_MERGED_PATH, index=False)
    print(f"Non-destructive merge complete: {OUT_MERGED_PATH}")
    print(f"Total rows: {len(merged):,} | Institutions: {merged['nama_universitas'].nunique()}")
    return merged


if __name__ == "__main__":
    merge_and_clean()
