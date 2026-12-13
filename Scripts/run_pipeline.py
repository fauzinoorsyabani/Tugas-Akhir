"""
End-to-End Reproducible BI Pipeline Orchestrator
================================================
Executes:
  1. Governed Kimball Star Schema ETL & 6-rule blocking assertion suite (run_etl.py)
  2. Star-Schema -> Looker Studio Master Table verification (generate_master_looker.py)
  3. 100% English 300 DPI Institutional Visualizations (run_visualisasi.py & generate_visualizations.py)
  4. Program-level Dual-Threshold Compliance Ranking Export (Scripts/Outputs/tabel_ranking_prodi.csv)
"""

import os
import sys
import pandas as pd

SCRIPT_DIR = os.path.abspath(os.path.dirname(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, ".."))
sys.path.insert(0, SCRIPT_DIR)
sys.path.append(os.path.join(SCRIPT_DIR, "ETL"))

from run_etl import run_etl
from generate_master_looker import generate_master_table
from run_visualisasi import generate_visualizations
from generate_visualizations import build_star_schema_figures


def main():
    print("=" * 68)
    print("RUNNING FULL END-TO-END GOVERNED BI PIPELINE")
    print("=" * 68)

    run_etl()
    generate_master_table()
    generate_visualizations()
    build_star_schema_figures()

    # Export dual-threshold ranking table for 2025/26 Odd using composite prodi_jenjang key
    master_path = os.path.join(PROJECT_ROOT, "Data", "Processed", "master_looker_unsil.csv")
    df = pd.read_csv(master_path)
    g25 = df[(df["id_waktu_sort"] == 20251) & (df["nilai_rasio"].notna())].copy()
    rank = g25[[
        "kode_prodi", "prodi_jenjang", "prodi_jenjang_en", "fakultas", "discipline_en",
        "akreditasi_prodi", "jumlah_mahasiswa", "jumlah_dosen_penghitung_rasio",
        "nilai_rasio", "statutory_limit", "is_violating", "min_lecturers_needed",
    ]].sort_values("nilai_rasio", ascending=False).reset_index(drop=True)
    rank.index += 1
    out_csv = os.path.join(SCRIPT_DIR, "Outputs", "tabel_ranking_prodi.csv")
    os.makedirs(os.path.dirname(out_csv), exist_ok=True)
    rank.to_csv(out_csv, index=True)
    print(f"\nSaved governed dual-threshold ranking table: {out_csv} ({len(rank)} active programs)")
    print("END-TO-END PIPELINE COMPLETED SUCCESSFULLY.")


if __name__ == "__main__":
    main()
