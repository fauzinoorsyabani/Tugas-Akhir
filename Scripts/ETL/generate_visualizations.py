"""
Star-Schema Driven English Visualization Script (300 DPI, Publication-Ready)
============================================================================
Reads the governed Kimball Star Schema directly (Fact_Kapasitas_Pendidikan,
Dim_Waktu, Dim_Prodi) using portable paths and exports four 300 DPI English
figures into Outputs/Visualizations/ with non-additive weighted ratio math.
"""

import os
import warnings
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns

warnings.filterwarnings("ignore")

SCRIPT_DIR = os.path.abspath(os.path.dirname(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, "..", ".."))
SCHEMA_DIR = os.path.join(PROJECT_ROOT, "Data", "Star_Schema")
OUT_DIR = os.path.join(PROJECT_ROOT, "Outputs", "Visualizations")
os.makedirs(OUT_DIR, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10.0,
    "axes.titlesize": 11.5,
    "axes.titleweight": "bold",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "figure.dpi": 300,
})


def build_star_schema_figures():
    fact = pd.read_csv(os.path.join(SCHEMA_DIR, "Fact_Kapasitas_Pendidikan.csv"))
    dim_waktu = pd.read_csv(os.path.join(SCHEMA_DIR, "Dim_Waktu.csv")).sort_values("id_waktu")
    dim_prodi = pd.read_csv(os.path.join(SCHEMA_DIR, "Dim_Prodi.csv"))

    fact["id_prodi"] = fact["id_prodi"].astype(str)
    dim_prodi["id_prodi"] = dim_prodi["id_prodi"].astype(str)

    df = fact.merge(dim_waktu, on="id_waktu", how="left").merge(dim_prodi, on="id_prodi", how="left", suffixes=("", "_dim"))
    valid = df[df["nilai_rasio"].notna()].copy()

    agg = valid.groupby(["id_waktu", "period_en"]).agg(
        total_students=("jumlah_mahasiswa", "sum"),
        ratio_lecturers=("jumlah_dosen_penghitung_rasio", "sum"),
    ).reset_index().sort_values("id_waktu")
    agg["weighted_ratio"] = agg["total_students"] / agg["ratio_lecturers"]

    # 1. Active Student Enrollment Trend
    fig, ax = plt.subplots(figsize=(9.0, 4.6), dpi=300)
    ax.plot(agg["period_en"], agg["total_students"], marker="o", color="#1F618D", lw=2.3, ms=7)
    for x_v, y_v in zip(agg["period_en"], agg["total_students"]):
        ax.annotate(f"{int(y_v):,}", (x_v, y_v), xytext=(0, 8), textcoords="offset points", ha="center", fontsize=8.8, fontweight="bold")
    ax.set_title("Active Student Enrollment Trajectory (Universitas Siliwangi)")
    ax.set_ylabel("Active Students (Headcount)")
    ax.set_xlabel("Academic Reporting Term")
    ax.set_ylim(14000, agg["total_students"].max() * 1.12)
    ax.grid(True, ls=":", alpha=0.45)
    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "grafik_mhs_unsil.png"), dpi=300, bbox_inches="tight")
    plt.close()

    # 2. Ratio-Eligible Lecturer Supply Trend
    fig, ax = plt.subplots(figsize=(9.0, 4.6), dpi=300)
    ax.plot(agg["period_en"], agg["ratio_lecturers"], marker="s", color="#117864", lw=2.3, ms=7)
    for x_v, y_v in zip(agg["period_en"], agg["ratio_lecturers"]):
        ax.annotate(f"{int(y_v):,}", (x_v, y_v), xytext=(0, 8), textcoords="offset points", ha="center", fontsize=8.8, fontweight="bold")
    ax.set_title("Ratio-Eligible Permanent Lecturer Supply (Universitas Siliwangi)")
    ax.set_ylabel("Ratio-Eligible Permanent Lecturers")
    ax.set_xlabel("Academic Reporting Term")
    ax.set_ylim(600, agg["ratio_lecturers"].max() * 1.12)
    ax.grid(True, ls=":", alpha=0.45)
    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "grafik_dosen_unsil.png"), dpi=300, bbox_inches="tight")
    plt.close()

    # 3. Non-Additive Weighted Institutional Ratio Bar Chart
    fig, ax = plt.subplots(figsize=(9.0, 4.8), dpi=300)
    bars = ax.bar(agg["period_en"], agg["weighted_ratio"], color="#2E86C1", edgecolor="#222222", lw=0.6, width=0.55)
    ax.axhline(45, color="#C0392B", ls="--", lw=1.5, label="Social/Humanities Limit (1:45)")
    ax.axhline(30, color="#E67E22", ls=":", lw=1.5, label="STEM/Health Limit (1:30)")
    for b, v in zip(bars, agg["weighted_ratio"]):
        ax.text(b.get_x() + b.get_width()/2, v + 0.7, f"{v:.2f}", ha="center", va="bottom", fontsize=9.0, fontweight="bold")
    ax.set_title("Institutional Weighted Lecturer-to-Student Ratio (Sum M / Sum D)")
    ax.set_ylabel("Students per Ratio-Eligible Lecturer")
    ax.set_xlabel("Academic Reporting Term")
    ax.set_ylim(0, 50)
    ax.legend(loc="upper right", fontsize=8.5, frameon=True)
    ax.grid(axis="y", ls=":", alpha=0.45)
    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "grafik_rasio_unsil.png"), dpi=300, bbox_inches="tight")
    plt.close()

    # 4. Top 10 Highest-Burden Study Programs (2025/26 Odd)
    latest = valid[valid["id_waktu"] == valid["id_waktu"].max()].sort_values("nilai_rasio", ascending=False).head(10).copy()
    latest["lbl"] = latest["program_name_en"] + " (" + latest["jenjang"] + ", " + np.where(latest["discipline_en"] == "STEM", "STEM", "Soc") + ")"
    fig, ax = plt.subplots(figsize=(10.5, 5.4), dpi=300)
    cols = ["#C0392B" if r["is_violating"] else "#2E86C1" for _, r in latest.iterrows()]
    bars2 = ax.barh(latest["lbl"], latest["nilai_rasio"], color=cols, edgecolor="#222222", lw=0.6)
    ax.axvline(45, color="#C0392B", ls="--", lw=1.5, label="Social/Humanities Limit (1:45)")
    ax.axvline(30, color="#E67E22", ls=":", lw=1.5, label="STEM/Health Limit (1:30)")
    ax.invert_yaxis()
    for b, (_, r) in zip(bars2, latest.iterrows()):
        ax.text(r["nilai_rasio"] + 0.6, b.get_y() + b.get_height()/2, f"{r['nilai_rasio']:.2f}", va="center", fontsize=8.5, fontweight="bold")
    ax.set_xlim(0, 62)
    ax.set_title("Top 10 Highest-Burden Study Programs (Universitas Siliwangi, 2025/26 Odd)")
    ax.set_xlabel("Lecturer-to-Student Ratio (Students per Lecturer)")
    ax.set_ylabel("Study Program (Degree Level, Cluster)")
    ax.legend(loc="lower right", fontsize=8.5, frameon=True)
    ax.grid(axis="x", ls=":", alpha=0.45)
    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "grafik_top10_rasio_prodi.png"), dpi=300, bbox_inches="tight")
    plt.close()

    print("All 4 Star-Schema English 300 DPI figures generated cleanly in:", OUT_DIR)


if __name__ == "__main__":
    build_star_schema_figures()
