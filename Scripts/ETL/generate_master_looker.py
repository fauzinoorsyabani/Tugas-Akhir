"""
Governed Master Flat Table Generator for Google Looker Studio
=============================================================
Joins the Kimball Star Schema (Fact_Kapasitas_Pendidikan + Dim_Prodi + Dim_Waktu
+ Dim_Universitas) using portable relative paths and preserves governed semantic-layer
keys (prodi_jenjang, id_waktu_sort, statutory_limit, min_lecturers_needed) to prevent
non-additive ratio summation and homonymous S1/S2 program collapse.
"""

import os
import pandas as pd

SCRIPT_DIR = os.path.abspath(os.path.dirname(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, "..", ".."))
SCHEMA_DIR = os.path.join(PROJECT_ROOT, "Data", "Star_Schema")
PROCESSED_DIR = os.path.join(PROJECT_ROOT, "Data", "Processed")


def generate_master_table():
    print("Building governed master table for Google Looker Studio from Star Schema...")

    fact = pd.read_csv(os.path.join(SCHEMA_DIR, "Fact_Kapasitas_Pendidikan.csv"))
    dim_prodi = pd.read_csv(os.path.join(SCHEMA_DIR, "Dim_Prodi.csv"))
    dim_waktu = pd.read_csv(os.path.join(SCHEMA_DIR, "Dim_Waktu.csv"))
    dim_univ = pd.read_csv(os.path.join(SCHEMA_DIR, "Dim_Universitas.csv"))

    # Align key types strictly prior to join
    fact["id_prodi"] = fact["id_prodi"].astype(str)
    dim_prodi["id_prodi"] = dim_prodi["id_prodi"].astype(str)
    fact["id_universitas"] = fact["id_universitas"].astype(str).str.zfill(6)
    dim_univ["id_universitas"] = dim_univ["id_universitas"].astype(str).str.zfill(6)

    # Assert 0 orphan foreign keys before merging
    orphan_fks = set(fact["id_prodi"]) - set(dim_prodi["id_prodi"])
    assert len(orphan_fks) == 0, f"Referential integrity error: orphan id_prodi {orphan_fks}"

    master = (
        fact.merge(dim_prodi, on="id_prodi", how="left", suffixes=("", "_dim"))
        .merge(dim_waktu, on="id_waktu", how="left")
        .merge(dim_univ, on="id_universitas", how="left")
    )

    ordered_cols = [
        "tahun_pelaporan", "semester", "tahun",
        "nama_program_studi", "jenjang", "status_prodi", "akreditasi_prodi",
        "nama_universitas", "jumlah_mahasiswa", "jumlah_dosen_penghitung_rasio",
        "dosen_tetap", "dosen_tidak_tetap", "total_dosen", "rasio_dosen_mahasiswa", "nilai_rasio",
        "kota", "provinsi", "id_universitas", "fakultas", "rumpun_ilmu",
        "id_prodi", "id_waktu", "period_en", "program_name_en", "discipline_en",
        "prodi_jenjang", "prodi_jenjang_en", "statutory_limit", "is_violating", "min_lecturers_needed",
    ]
    master_final = master[[c for c in ordered_cols if c in master.columns]].rename(
        columns={"id_universitas": "kode_pt", "id_prodi": "kode_prodi", "id_waktu": "id_waktu_sort"}
    )
    master_final = master_final.sort_values(["id_waktu_sort", "prodi_jenjang"]).reset_index(drop=True)

    os.makedirs(PROCESSED_DIR, exist_ok=True)
    out_path = os.path.join(PROCESSED_DIR, "master_looker_unsil.csv")
    master_final.to_csv(out_path, index=False)

    print(f"DONE: Governed Master Table saved to {out_path}")
    print(f"Rows: {len(master_final)} | Unique Prodi_Jenjang: {master_final['prodi_jenjang'].nunique()} | Semesters: {master_final['id_waktu_sort'].nunique()}")


if __name__ == "__main__":
    generate_master_table()
