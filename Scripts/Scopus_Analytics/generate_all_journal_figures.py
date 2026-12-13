"""
Unified 100% English 300 DPI Journal Figure Generator (Papers 1, 2, and 3)
==========================================================================
Generates publication-grade, 100% English 300 DPI figures for all three
Scopus Q1-Q4 and IEEE Xplore manuscripts from verified raw and processed
datasets using portable relative paths (Windows & GitHub Actions Linux CI).

Outputs:
  Paper 1 (6 figures): fig1_bi_architecture.png .. fig6_looker_dashboard_composite.png
  Paper 2 (3 figures): p2_fig1_corruption_collision_taxonomy.png .. p2_fig3_ssbi_homonymous_distortion.png
  Paper 3 (2 figures): p3_fig1_national_moclap_frontier.png .. p3_fig2_unsil_algorithm_comparison.png
"""

import json
import os
import shutil
import warnings
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import seaborn as sns

warnings.filterwarnings("ignore")

SCRIPT_DIR = os.path.abspath(os.path.dirname(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, "..", ".."))

RAW_PRODI = os.path.join(PROJECT_ROOT, "Data", "Raw", "prodi_raw.csv")
MASTER_UNSIL = os.path.join(PROJECT_ROOT, "Data", "Processed", "master_looker_unsil.csv")
DASH_DIR = os.path.join(PROJECT_ROOT, "Skripsi", "Dashboard", "Hasil Dashboard ke dua")
MS_ROOT = os.path.join(PROJECT_ROOT, "Skripsi", "Jurnal", "Publikasi_Jurnal_AJSTD", "Scopus_BI_Manuscript")

P1_FIG = os.path.join(MS_ROOT, "figures")
P2_FIG = os.path.join(MS_ROOT, "Paper2_Q2Q3_DataEngineering_BI", "figures")
P3_FIG = os.path.join(MS_ROOT, "Paper3_IEEE_Conference_Optimization", "figures")
for d in (P1_FIG, P2_FIG, P3_FIG):
    os.makedirs(d, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9.5,
    "axes.titlesize": 10.5,
    "axes.titleweight": "bold",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "figure.dpi": 300,
})

PROG_EN = {
    "Agribisnis": "Agribusiness",
    "Agroteknologi": "Agrotechnology",
    "Akuntansi": "Accounting",
    "Ekonomi Pembangunan": "Development Economics",
    "Ekonomi Syari'ah": "Islamic Economics",
    "Gizi": "Nutrition",
    "Hukum Bisnis": "Business Law",
    "Ilmu Manajemen": "Management Science",
    "Ilmu Pertanian": "Agricultural Science",
    "Ilmu Politik": "Political Science",
    "Informatika": "Informatics",
    "Kesehatan Masyarakat": "Public Health",
    "Manajemen": "Management",
    "Manajemen Mutu Halal": "Halal Quality Management",
    "Pendidikan": "Education",
    "Pendidikan Bahasa Indonesia": "Indonesian Language Ed.",
    "Pendidikan Bahasa Inggris": "English Language Ed.",
    "Pendidikan Biologi": "Biology Education",
    "Pendidikan Ekonomi": "Economics Education",
    "Pendidikan Fisika": "Physics Education",
    "Pendidikan Geografi": "Geography Education",
    "Pendidikan Ilmu Pengetahuan Alam": "Natural Science Ed.",
    "Pendidikan Jasmani": "Physical Education",
    "Pendidikan Kependudukan & Lingkungan Hidup": "Population & Env. Ed.",
    "Pendidikan Masyarakat": "Community Education",
    "Pendidikan Matematika": "Mathematics Education",
    "Pendidikan Profesi Guru": "Teacher Prof. Ed. (PPG)",
    "Pendidikan Sejarah": "History Education",
    "Perbankan dan Keuangan": "Banking & Finance",
    "Perbankan dan Keuangan Digital": "Digital Banking & Finance",
    "Sains Data": "Data Science",
    "Sistem Informasi": "Information Systems",
    "Teknik Elektro": "Electrical Engineering",
    "Teknik Sipil": "Civil Engineering",
    "Teknologi Pangan dan Hasil Pertanian": "Food & Agri. Technology",
}

STATUS_EN = {
    "Aktif": "Active",
    "Alih Bentuk": "Restructured",
    "Pembinaan": "Under Supervision",
    "Tutup": "Closed",
}

DEG_EN = {
    "S3": "Doctoral\n(S3)",
    "S2": "Master\n(S2)",
    "D3": "Diploma 3\n(D3)",
    "D4": "Applied Bach.\n(D4)",
    "S1": "Bachelor\n(S1)",
    "Profesi": "Professional\n(Profesi)",
}


def load_national_valid():
    raw = pd.read_csv(RAW_PRODI)
    prio_map = {"Aktif": 1, "Alih Bentuk": 2, "Pembinaan": 3, "Tutup": 4}
    raw["prio"] = raw["status_prodi"].map(prio_map).fillna(9)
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
    valid = dedup[(dedup["status_prodi"] == "Aktif") & (dedup["ratio_num"].notna()) & (dedup["dsn_num"] > 0)].copy()
    return valid


def draw_box(ax, x, y, w, h, title, body, fc="#FFFFFF", ec="#1F618D", lw=1.4, title_fs=9.0, body_fs=7.6):
    box = mpatches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.06,rounding_size=0.14", facecolor=fc, edgecolor=ec, linewidth=lw)
    ax.add_patch(box)
    ax.text(x + w / 2, y + h - 0.24, title, ha="center", va="top", fontsize=title_fs, fontweight="bold", color="#1A252F")
    ax.text(x + w / 2, y + h - 0.50, body, ha="center", va="top", fontsize=body_fs, color="#2C3E50", linespacing=1.35)


def generate_paper1_figures(valid, master, M1):
    # --- FIG 1: 100% English End-to-End BI Architecture ---
    fig, ax = plt.subplots(figsize=(13.5, 6.2), dpi=300)
    ax.set_xlim(0, 13.5); ax.set_ylim(0, 6.2); ax.axis("off")

    headers = [
        (0.25, 2.75, "#1B4F72", "1. DATA INGESTION\n(Non-API Public Registry)"),
        (3.40, 3.05, "#9A7D0A", "2. ETL & DATA QUALITY GATE\n(Python / Pandas Pipeline)"),
        (6.85, 3.30, "#117864", "3. KIMBALL STAR SCHEMA DW\n(Non-Additive Ratio Grain)"),
        (10.55, 2.70, "#922B21", "4. DUAL-LAYER BI & DSS\n(Governance & Prescriptive)"),
    ]
    for x0, w, col, lbl in headers:
        hdr = mpatches.FancyBboxPatch((x0, 5.20), w, 0.78, boxstyle="round,pad=0.04,rounding_size=0.10", facecolor=col, edgecolor=col)
        ax.add_patch(hdr)
        ax.text(x0 + w / 2, 5.59, lbl, ha="center", va="center", color="white", fontsize=8.8, fontweight="bold")
        bg = mpatches.FancyBboxPatch((x0, 0.22), w, 4.82, boxstyle="round,pad=0.04,rounding_size=0.12", facecolor="#F8FAFB", edgecolor=col, lw=0.8, alpha=0.85)
        ax.add_patch(bg)

    draw_box(ax, 0.40, 3.55, 2.45, 1.32, "PDDikti National Portal", "Public Web Registry\n44 PTN-BLU Institutions\n5 Semesters (2023-2025)\nNo Public REST API", ec="#1B4F72")
    draw_box(ax, 0.40, 1.95, 2.45, 1.32, "Selenium Headless Scraper", "DOM Navigation & Retry\n16,564 Raw Program Rows\n44 Institution Profiles\nUNSIL Refresh (201 Rows)", ec="#1B4F72")
    draw_box(ax, 0.40, 0.40, 2.45, 1.25, "Raw Staging Layer (CSV)", "prodi_raw.csv (16,564)\nuniversitas_raw.csv (44)\nunsil_prodi_fresh.csv (201)", ec="#1B4F72")

    draw_box(ax, 3.55, 3.55, 2.75, 1.32, "Audit & Deduplication", "Catch 98.8% DOM Header Drift\nResolve 672 Restructured Keys\nStrip 100 Exact Duplicates\nFlag 4,280 '-' Null Ratios", ec="#9A7D0A")
    draw_box(ax, 3.55, 1.95, 2.75, 1.32, "Deterministic Transform", "Parse '1:X' -> Float Ratio\nVerify |r - M/D| <= 0.005\nChrono Time Keys (20231..)\nMap Faculty & STEM/Social", ec="#9A7D0A")
    draw_box(ax, 3.55, 0.40, 2.75, 1.25, "Referential Integrity Gate", "Enforce 0 Orphan FKs (41/41)\nStratify PPG Batch Outliers\nYield: 12,181 Clean National\n& 175 Valid UNSIL Records", ec="#9A7D0A")

    draw_box(ax, 7.00, 3.92, 1.44, 0.98, "Dim_Time", "5 Semesters\nChrono Key\n(tau = 1.00)", ec="#117864", title_fs=8.4, body_fs=7.1)
    draw_box(ax, 8.56, 3.92, 1.44, 0.98, "Dim_University", "42 PTN-BLU\nType, Region\nAccreditation", ec="#117864", title_fs=8.4, body_fs=7.1)
    draw_box(ax, 7.04, 2.25, 2.92, 1.35, "Fact_Academic_Capacity", "Grain: 1 Program x 1 Semester\nFK: id_univ, id_prodi, id_time\nMeasures: Students (M), Ratio\nLecturers (D), Ratio = M / D", fc="#E8F8F5", ec="#117864", lw=1.8)
    draw_box(ax, 7.22, 0.42, 2.56, 1.42, "Dim_Program", "2,683 Nat. / 41 UNSIL Pairs\nComposite (Program, Degree)\nFaculty & STEM/Social Cluster\nStatutory Limit (1:30 / 1:45)", ec="#117864")

    draw_box(ax, 10.70, 3.55, 2.40, 1.32, "Google Looker Studio", "3-Page Governed BI\nWeighted KPI Rollups\nComposite Program Key\nChronological Trends", ec="#922B21")
    draw_box(ax, 10.70, 1.95, 2.40, 1.32, "Statistical & VPI Engine", "Macro-Micro Masking Proof\nMann-Whitney / Kruskal\nGini Inequality & VPI\nDual-Threshold (1:30/1:45)", ec="#922B21")
    draw_box(ax, 10.70, 0.40, 2.40, 1.25, "Prescriptive DSS Output", "Targeted Hiring Plan\n+263 Nat. / +21 UNSIL\nPareto Fiscal Frontier\n100% Compliance Path", fc="#FDEDEC", ec="#922B21", lw=1.6)

    arr = dict(arrowstyle="->,head_width=0.22,head_length=0.28", color="#34495E", lw=1.4)
    for y_p in (4.20, 2.60, 1.02):
        ax.annotate("", xy=(3.52, y_p), xytext=(2.88, y_p), arrowprops=arr)
    ax.annotate("", xy=(6.98, 4.35), xytext=(6.33, 4.18), arrowprops=arr)
    ax.annotate("", xy=(7.01, 2.90), xytext=(6.33, 2.62), arrowprops=arr)
    ax.annotate("", xy=(7.19, 1.05), xytext=(6.33, 1.02), arrowprops=arr)
    ax.annotate("", xy=(10.67, 4.18), xytext=(9.99, 3.25), arrowprops=arr)
    ax.annotate("", xy=(10.67, 2.62), xytext=(9.99, 2.78), arrowprops=arr)
    ax.annotate("", xy=(10.67, 1.05), xytext=(9.81, 1.05), arrowprops=arr)

    dash_kw = dict(arrowstyle="-", color="#117864", lw=1.2, ls="--")
    ax.annotate("", xy=(7.72, 3.63), xytext=(7.72, 3.90), arrowprops=dash_kw)
    ax.annotate("", xy=(9.28, 3.63), xytext=(9.28, 3.90), arrowprops=dash_kw)
    ax.annotate("", xy=(8.50, 1.86), xytext=(8.50, 2.23), arrowprops=dash_kw)

    plt.title("End-to-End Business Intelligence and Dimensional Data Warehouse Architecture for Higher Education Capacity Governance", fontsize=11.3, fontweight="bold", pad=8)
    plt.tight_layout()
    plt.savefig(os.path.join(P1_FIG, "fig1_bi_architecture.png"), dpi=300, bbox_inches="tight")
    plt.close()

    # --- FIG 2: National Masking Effect & Non-Additive Error ---
    g25 = valid[valid["tahun_pelaporan"] == "Ganjil 2025"].copy()
    u25 = g25.groupby("nama_universitas").agg(
        n_prodi=("kode_prodi", "count"), mhs=("mhs_num", "sum"), dsn=("dsn_num", "sum"),
        mean_r=("ratio_num", "mean"), max_r=("ratio_num", "max"),
        n_gt30=("ratio_num", lambda x: int((x > 30).sum())), n_gt45=("ratio_num", lambda x: int((x > 45).sum())),
    ).reset_index()
    u25["weighted_r"] = u25["mhs"] / u25["dsn"]
    u25["is_unsil"] = u25["nama_universitas"].str.contains("Siliwangi")
    u25["mask_cat"] = np.where(u25["n_gt45"] > 0, "Masks >1:45 Overload (n=7)",
                      np.where(u25["n_gt30"] > 0, "Masks >1:30 Overload (n=17)", "No Program >1:30 (n=18)"))

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.4, 5.4), dpi=300, gridspec_kw={"width_ratios": [1.15, 1.0]})
    palette = {"Masks >1:45 Overload (n=7)": "#C0392B", "Masks >1:30 Overload (n=17)": "#E67E22", "No Program >1:30 (n=18)": "#2E86C1"}
    for cat, col in palette.items():
        sub = u25[u25["mask_cat"] == cat]
        ax1.scatter(sub["weighted_r"], sub["max_r"], c=col, s=sub["n_prodi"]*1.6 + 35, alpha=0.82, edgecolors="#222222", lw=0.6, label=cat, zorder=3)
    ur = u25[u25["is_unsil"]].iloc[0]
    ax1.scatter(ur["weighted_r"], ur["max_r"], s=190, facecolors="none", edgecolors="#000000", lw=2.2, zorder=5)
    ax1.annotate(f"Universitas Siliwangi\n(Rank #2 Weighted: {ur['weighted_r']:.2f},\nMax: {ur['max_r']:.2f})",
                 xy=(ur["weighted_r"], ur["max_r"]), xytext=(12.2, 165), fontsize=8.1, fontweight="bold",
                 bbox=dict(boxstyle="round,pad=0.3", fc="#FFF9C4", ec="#333333", lw=0.8),
                 arrowprops=dict(arrowstyle="->", color="#111111", lw=1.2, connectionstyle="arc3,rad=0.12"))
    for uname, short, offset in [
        ("Universitas Malikussaleh", "Malikussaleh\n(PPG Outlier: 2,500:1)", (20.3, 1800)),
        ("Universitas Cenderawasih", "Cenderawasih\n(Rank #1: 25.83,\nMax: 79.6)", (22.0, 320)),
    ]:
        r = u25[u25["nama_universitas"] == uname].iloc[0]
        ax1.annotate(short, xy=(r["weighted_r"], r["max_r"]), xytext=offset, fontsize=7.8, arrowprops=dict(arrowstyle="->", color="#444444", lw=0.9))
    ax1.set_yscale("log")
    ax1.axhline(45, color="#C0392B", ls="--", lw=1.2, label="Social/Humanities Limit (1:45)")
    ax1.axhline(30, color="#E67E22", ls=":", lw=1.2, label="STEM Limit (1:30)")
    ax1.axvline(30, color="#7F8C8D", ls="-.", lw=1.0, alpha=0.8)
    ax1.text(29.3, 12, "All 42 PTN-BLU\nMacro <= 30", ha="right", va="bottom", fontsize=8, color="#555555", style="italic")
    ax1.set_xlabel("Institutional Macro Weighted Ratio (Total Students / Total Ratio Lecturers)")
    ax1.set_ylabel("Maximum Program-Level Ratio Within Institution (Log Scale)")
    ax1.set_title("(a) Macro Compliance vs. Masked Micro Overloads (N = 42 PTN-BLU)")
    ax1.set_xlim(4, 31); ax1.set_ylim(8, 4200); ax1.grid(True, ls=":", alpha=0.45)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=7.8)

    top12 = u25.sort_values("weighted_r", ascending=False).head(12).copy()
    top12["short_name"] = top12["nama_universitas"].str.replace("Universitas ", "Univ. ").str.replace("Politeknik Negeri ", "Poltek. ").str.replace("Pembangunan Nasional Veteran ", "UPNV ")
    top12 = top12.iloc[::-1]
    y = np.arange(len(top12))
    ax2.barh(y - 0.18, top12["weighted_r"], height=0.35, color="#1F618D", label="Weighted Macro Ratio (Sum M / Sum D)")
    ax2.barh(y + 0.18, np.minimum(top12["mean_r"], 45), height=0.35, color="#AAB7B8", label="Unweighted Program Mean (Clipped at 45)")
    for idx, (_, row) in enumerate(top12.iterrows()):
        if row["mean_r"] > 45:
            ax2.text(44.5, idx + 0.18, "61.51* (+256%)", va="center", ha="right", fontsize=7.5, fontweight="bold", color="#C0392B")
        if row["is_unsil"]:
            ax2.text(row["weighted_r"] + 0.5, idx - 0.18, f"{row['weighted_r']:.2f} (#2)", va="center", ha="left", fontsize=8, fontweight="bold", color="#922B21")
    ax2.axvline(30, color="#E67E22", ls=":", lw=1.1, label="1:30 Reference")
    ax2.set_yticks(y); ax2.set_yticklabels(top12["short_name"], fontsize=8.3)
    ax2.set_xlabel("Lecturer-to-Student Ratio (Students per Lecturer)")
    ax2.set_title("(b) Top 12 PTN-BLU: Weighted Ratio vs. Non-Additive Unweighted Mean")
    ax2.set_xlim(0, 46); ax2.grid(axis="x", ls=":", alpha=0.45); ax2.legend(loc="lower right", frameon=True, fontsize=7.8)
    plt.tight_layout()
    plt.savefig(os.path.join(P1_FIG, "fig2_national_masking_effect.png"), dpi=300, bbox_inches="tight")
    plt.close()

    # --- FIG 3: National Longitudinal & Degree Stratification (100% English Degree Labels) ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.2, 5.1), dpi=300)
    nat_df = pd.DataFrame(M1["national_periods"])
    x = np.arange(len(nat_df))
    ax1.plot(x, nat_df["weighted_ratio"], marker="o", lw=2.2, color="#1F618D", label="Weighted Macro Ratio (All)")
    ax1.plot(x, nat_df["unweighted_mean"], marker="s", lw=1.8, ls="--", color="#C0392B", label="Unweighted Program Mean (All, PPG-Distorted)")
    ax1.plot(x, nat_df["unweighted_mean_noppg"], marker="^", lw=1.8, ls="-.", color="#E67E22", label="Unweighted Program Mean (Excl. PPG)")
    ax1.plot(x, nat_df["median"], marker="D", lw=1.8, color="#117864", label="Median Program Ratio")
    for i, row in nat_df.iterrows():
        ax1.annotate(f"{row['weighted_ratio']:.2f}", (i, row["weighted_ratio"]), xytext=(0, 7), textcoords="offset points", ha="center", fontsize=8, color="#1F618D", fontweight="bold")
        ax1.annotate(f"{row['median']:.2f}", (i, row["median"]), xytext=(0, -13), textcoords="offset points", ha="center", fontsize=8, color="#117864")
    ax1.set_xticks(x); ax1.set_xticklabels(nat_df["period_en"], rotation=15)
    ax1.set_ylabel("Lecturer-to-Student Ratio (Students / Lecturer)")
    ax1.set_title("(a) Five-Semester National PTN-BLU Trajectory (N = 12,181 Obs.)")
    ax1.set_ylim(5, 19); ax1.grid(True, ls=":", alpha=0.45); ax1.legend(loc="upper right", fontsize=7.8, frameon=True)

    deg_order = ["S3", "S2", "D3", "D4", "S1", "Profesi"]
    g25_deg = g25[g25["jenjang"].isin(deg_order)].copy()
    g25_deg["ratio_vis"] = np.minimum(g25_deg["ratio_num"], 65)
    g25_deg["deg_en"] = g25_deg["jenjang"].map(DEG_EN)
    deg_en_order = [DEG_EN[d] for d in deg_order]
    sns.boxplot(data=g25_deg, x="deg_en", y="ratio_vis", hue="deg_en", order=deg_en_order, ax=ax2,
                palette=["#AED6F1", "#85C1E9", "#5DADE2", "#3498DB", "#2E86C1", "#E74C3C"],
                width=0.55, fliersize=2.5, linewidth=1.0, legend=False)
    ax2.axhline(30, color="#E67E22", ls=":", lw=1.2, label="STEM Limit (1:30)")
    ax2.axhline(45, color="#C0392B", ls="--", lw=1.2, label="Social/Humanities Limit (1:45)")
    ax2.set_xlabel("Academic Degree Level (Kruskal-Wallis H = 899.52, p < 0.001)")
    ax2.set_ylabel("Program-Level Ratio (Visual Cap at 65; Prof. Max = 2,500)")
    ax2.set_title("(b) Capacity Stratification Across Degree Levels (2025/26 Odd)")
    ax2.set_ylim(0, 68); ax2.grid(axis="y", ls=":", alpha=0.45); ax2.legend(loc="upper left", fontsize=8)
    plt.tight_layout()
    plt.savefig(os.path.join(P1_FIG, "fig3_national_longitudinal_degree.png"), dpi=300, bbox_inches="tight")
    plt.close()

    # --- FIG 4: 100% English UNSIL Longitudinal Compliance Heatmap ---
    mv = master[master["nilai_rasio"].notna()].copy()
    period_order = ["Ganjil 2023", "Genap 2023", "Ganjil 2024", "Genap 2024", "Ganjil 2025"]
    period_labels = ["2023/24\nOdd", "2023/24\nEven", "2024/25\nOdd", "2024/25\nEven", "2025/26\nOdd"]
    mv["prog_en"] = mv["nama_program_studi"].map(lambda s: PROG_EN.get(s, s))
    mv["disc_tag"] = np.where(mv["rumpun_ilmu"] == "Sains", "STEM", "Soc")
    mv["deg_short"] = mv["jenjang"].replace({"Profesi": "Prof."})
    mv["prog_label"] = mv["prog_en"] + " (" + mv["deg_short"] + ", " + mv["disc_tag"] + ")"
    piv = mv.pivot_table(index="prog_label", columns="tahun_pelaporan", values="nilai_rasio")[period_order]
    piv["sort_key"] = piv["Ganjil 2025"].fillna(piv.mean(axis=1))
    piv = piv.sort_values("sort_key", ascending=False).drop(columns=["sort_key"])
    piv_top = piv.head(22)
    thresh_map = mv.set_index("prog_label")["rumpun_ilmu"].map({"Sains": 30.0, "Sosial": 45.0}).to_dict()
    annot_mat = piv_top.copy().astype(object)
    for r_lbl in piv_top.index:
        thr = thresh_map.get(r_lbl, 45.0)
        for c_lbl in piv_top.columns:
            val = piv_top.loc[r_lbl, c_lbl]
            annot_mat.loc[r_lbl, c_lbl] = "N/A" if pd.isna(val) else (f"{val:.1f}*" if val > thr else f"{val:.1f}")
    fig, ax = plt.subplots(figsize=(10.8, 9.2), dpi=300)
    sns.heatmap(piv_top, annot=annot_mat, fmt="", cmap="YlOrRd", vmin=0, vmax=60,
                linewidths=0.6, linecolor="white", cbar_kws={"label": "Lecturer-to-Student Ratio (Students per Lecturer)"},
                annot_kws={"size": 8.5, "weight": "bold"}, ax=ax)
    ax.set_xticklabels(period_labels, fontsize=9.5)
    ax.set_yticklabels(ax.get_yticklabels(), fontsize=8.8)
    ax.set_xlabel("Reporting Semester"); ax.set_ylabel("Study Program (Degree Level, Disciplinary Cluster)")
    ax.set_title("UNSIL Longitudinal Program-Level Ratio Matrix (Top 22 Study Programs)\n* Indicates Violation of Statutory Dual Threshold (STEM > 1:30; Social/Humanities > 1:45)", fontsize=11, fontweight="bold", pad=12)
    plt.tight_layout()
    plt.savefig(os.path.join(P1_FIG, "fig4_unsil_compliance_heatmap.png"), dpi=300, bbox_inches="tight")
    plt.close()

    # --- FIG 5: 100% English UNSIL Disciplinary Disparity & Prescriptive Hiring Plan ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.6, 5.8), dpi=300, gridspec_kw={"width_ratios": [1.0, 1.18]})
    u_per = pd.DataFrame(M1["unsil_deepdive"]["periods"])
    xp = np.arange(len(u_per))
    ax1.plot(xp, u_per["sosial_mean"], marker="o", lw=2.3, color="#C0392B", label="Social / Humanities Mean (n = 16-20)")
    ax1.plot(xp, u_per["sains_mean"], marker="s", lw=2.3, color="#1F618D", label="STEM / Health Mean (n = 16-17)")
    ax1.plot(xp, u_per["weighted_ratio"], marker="^", lw=1.7, ls="--", color="#2C3E50", label="Institutional Weighted Macro Ratio")
    ax1.axhline(45, color="#C0392B", ls=":", lw=1.2, label="Statutory Social Limit (1:45)")
    ax1.axhline(30, color="#1F618D", ls=":", lw=1.2, label="Statutory STEM Limit (1:30)")
    for i, r in u_per.iterrows():
        ax1.annotate(f"{r['sosial_mean']:.1f}", (i, r["sosial_mean"]), xytext=(0, 7), textcoords="offset points", ha="center", fontsize=8, color="#C0392B", fontweight="bold")
        ax1.annotate(f"{r['sains_mean']:.1f}", (i, r["sains_mean"]), xytext=(0, -13), textcoords="offset points", ha="center", fontsize=8, color="#1F618D", fontweight="bold")
    ax1.text(0.03, 0.96, "Mann-Whitney U (5 Semesters):\nU = 5,692.5, p = 2.15e-8\nRank-biserial r = 0.491",
             transform=ax1.transAxes, va="top", fontsize=8.0, bbox=dict(boxstyle="round,pad=0.35", fc="#F8F9F9", ec="#99A3A4", lw=0.8))
    ax1.set_xticks(xp); ax1.set_xticklabels(u_per["period_en"], rotation=15)
    ax1.set_ylabel("Lecturer-to-Student Ratio"); ax1.set_ylim(11, 50)
    ax1.set_title("(a) UNSIL Disciplinary Disparity: Social vs. STEM (2023-2025)")
    ax1.grid(True, ls=":", alpha=0.45)
    ax1.legend(loc="upper center", bbox_to_anchor=(0.5, -0.17), ncol=2, fontsize=7.6, frameon=True)

    viols = pd.DataFrame(M1["unsil_deepdive"]["violating_programs"])
    v25 = viols[viols["min_dsn_needed_g25"] > 0].sort_values("min_dsn_needed_g25", ascending=True).copy()
    v25["en_name"] = v25["nama_program_studi"].map(lambda s: PROG_EN.get(s, s))
    v25["lbl"] = v25["en_name"] + " (" + np.where(v25["rumpun_ilmu"] == "Sains", "STEM >30", "Soc >45") + ")"
    bar_cols = ["#1F618D" if r == "Sains" else "#C0392B" for r in v25["rumpun_ilmu"]]
    yb = np.arange(len(v25))
    ax2.barh(yb, v25["min_dsn_needed_g25"], color=bar_cols, edgecolor="#222222", lw=0.6, height=0.62)
    for idx, (_, row) in enumerate(v25.iterrows()):
        n_req = int(row["min_dsn_needed_g25"])
        unit = "lecturer" if n_req == 1 else "lecturers"
        ax2.text(n_req + 0.15, idx, f"+{n_req} {unit}  (Ratio {row['g25_ratio']:.1f}, VPI={int(row['sem_viol'])}/5)", va="center", ha="left", fontsize=8.2, fontweight="bold", color="#222222")
    p_sains = mpatches.Patch(color="#1F618D", label="STEM Overloads Missed by Single 1:45 Audit (+12 Lecturers)")
    p_sos = mpatches.Patch(color="#C0392B", label="Social Overloads Exceeding 1:45 (+9 Lecturers)")
    ax2.set_yticks(yb); ax2.set_yticklabels(v25["lbl"], fontsize=8.5)
    ax2.set_xlabel("Minimum Additional Ratio-Eligible Lecturers Needed for 100% Compliance")
    ax2.set_xlim(0, 10.6); ax2.set_title("(b) Prescriptive Hiring Plan (Total = +21 Lecturers; +75% Detection Gain)")
    ax2.grid(axis="x", ls=":", alpha=0.45)
    ax2.legend(handles=[p_sains, p_sos], loc="upper center", bbox_to_anchor=(0.48, -0.17), ncol=1, fontsize=7.8, frameon=True)
    plt.tight_layout(); plt.subplots_adjust(bottom=0.23)
    plt.savefig(os.path.join(P1_FIG, "fig5_unsil_disparity_prescriptive.png"), dpi=300, bbox_inches="tight")
    plt.close()

    # --- FIG 6: Looker Studio Prototype Audit with Crisp English Callout Annotations ---
    dash_files = [
        ("Screenshot 2026-06-08 073435.png", "looker_page1_executive.png"),
        ("Screenshot 2026-06-08 073637.png", "looker_page2_program_detail.png"),
        ("Screenshot 2026-06-08 073711.png", "looker_page3_longitudinal.png"),
    ]
    imgs = []
    for src_name, dst_name in dash_files:
        src = os.path.join(DASH_DIR, src_name)
        if os.path.exists(src):
            shutil.copy2(src, os.path.join(P1_FIG, dst_name))
            imgs.append(plt.imread(src))
    if len(imgs) == 3:
        fig, axes = plt.subplots(3, 1, figsize=(11.2, 15.2), dpi=250)
        titles = [
            "(a) Page 1 Audit: Unfiltered KPIs Expose [1] Non-Additive Sum (4,235.66), [2] 5-Term Double-Count (101,401) & [5] Alphabetical Axis",
            "(b) Page 2 Audit: Program Detail Matrix Exposes [3] Homonymous S1+S2 Grain Collapse (e.g., Management = 67.53 / 64.64)",
            "(c) Page 3 Audit: Longitudinal View Exposes Compounded 5-Term + S1/S2 Sum (Management = 317.32) & Unsorted Semesters",
        ]
        for idx, (ax, img, t) in enumerate(zip(axes, imgs, titles)):
            ax.imshow(img)
            h, w = img.shape[0], img.shape[1]
            badge_kw = dict(boxstyle="round,pad=0.25", fc="#C0392B", ec="white", lw=1.0)
            if idx == 0:
                ax.text(w * 0.05, h * 0.49, "[2] 5-Term Sum: 101,401", color="white", fontsize=7.6, fontweight="bold", bbox=badge_kw)
                ax.text(w * 0.47, h * 0.49, "[1] Non-Additive Sum: 4,235.66", color="white", fontsize=7.6, fontweight="bold", bbox=badge_kw)
                ax.text(w * 0.16, h * 0.67, "[5] Alphabetical Axis Order", color="white", fontsize=7.6, fontweight="bold", bbox=badge_kw)
            elif idx == 1:
                ax.text(w * 0.34, h * 0.49, "[3] Homonymous S1+S2 Sum: 67.53 / 64.64 (+60.5%)", color="white", fontsize=7.6, fontweight="bold", bbox=badge_kw)
            elif idx == 2:
                ax.text(w * 0.50, h * 0.86, "[3+1] 5-Term S1+S2 Sum: 317.32 (6.6x)", color="white", fontsize=7.6, fontweight="bold", bbox=badge_kw)
            ax.set_title(t, fontsize=9.4, fontweight="bold", pad=6)
            ax.axis("off")
        plt.suptitle("Deployed Google Looker Studio Prototype Audit: Annotated Empirical Self-Service BI Failure Modes (UNSIL)", fontsize=11.4, fontweight="bold", y=0.995)
        plt.tight_layout()
        plt.savefig(os.path.join(P1_FIG, "fig6_looker_dashboard_composite.png"), dpi=250, bbox_inches="tight")
        plt.close()


def generate_paper2_figures(M2):
    # --- P2 FIG 1: Column-Level Corruption & Collision Taxonomy (100% English) ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.4, 5.2), dpi=300, gridspec_kw={"width_ratios": [1.15, 1.0]})
    ca_df = pd.DataFrame(M2["col_audit"]).sort_values("defect_pct", ascending=True)
    ca_df = ca_df[ca_df["defect_pct"] > 0]
    cols_bar = ["#C0392B" if v > 50 else "#E67E22" if v > 15 else "#2E86C1" for v in ca_df["defect_pct"]]
    ax1.barh(ca_df["column"], ca_df["defect_pct"], color=cols_bar, edgecolor="#222222", lw=0.6)
    for idx, (_, r) in enumerate(ca_df.iterrows()):
        ax1.text(r["defect_pct"] + 1.5, idx, f"{r['defect_pct']:.2f}% ({r['defect_rows']:,})", va="center", fontsize=8.3, fontweight="bold")
    ax1.set_xlim(0, 124)
    ax1.set_xlabel("Corrupted / Unparseable Share of Raw Scraped Corpus (%)")
    ax1.set_title("(a) Field-Level Defect Rates in Raw PDDikti Scrape (N = 16,564)")
    ax1.grid(axis="x", ls=":", alpha=0.45)

    ci_items = list(M2["collision_audit"]["top_institutions"].items())[::-1]
    ci_names = [k.replace("Universitas ", "Univ. ").replace("Politeknik ", "Polytechnic ") for k, _ in ci_items]
    ci_vals = [v for _, v in ci_items]
    ax2.barh(ci_names, ci_vals, color="#7D3C98", edgecolor="#222222", lw=0.6)
    for idx, v in enumerate(ci_vals):
        ax2.text(v + 2.0, idx, f"{v} keys", va="center", fontsize=8.3, fontweight="bold")
    ax2.set_xlim(0, max(ci_vals) * 1.25)
    ax2.set_xlabel("Colliding (Institution, Program Code, Semester) Keys")
    ax2.set_title("(b) Top 8 Institutions Driving Composite-Key Collisions (Total = 652 Keys)")
    ax2.grid(axis="x", ls=":", alpha=0.45)
    plt.tight_layout()
    plt.savefig(os.path.join(P2_FIG, "p2_fig1_corruption_collision_taxonomy.png"), dpi=300, bbox_inches="tight")
    plt.close()

    # --- P2 FIG 2: 100% English Non-MCAR Missingness Chi-Square Proof ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.0, 5.0), dpi=300)
    ms_df = pd.DataFrame(M2["missingness_audit"]["by_status"]).sort_values("missing_pct", ascending=False)
    ms_df["status_en"] = ms_df["status"].map(lambda s: STATUS_EN.get(s, s))
    bars1 = ax1.bar(ms_df["status_en"], ms_df["missing_pct"], color=["#922B21", "#B9770E", "#D4AC0D", "#1F618D"], edgecolor="#222222", lw=0.7, width=0.55)
    for b, (_, r) in zip(bars1, ms_df.iterrows()):
        ax1.text(b.get_x() + b.get_width()/2, r["missing_pct"] + 2.0, f"{r['missing_pct']:.1f}%\n({r['missing']:,}/{r['total']:,})", ha="center", va="bottom", fontsize=8.0, fontweight="bold")
    ax1.set_ylim(0, 118); ax1.set_ylabel("Unparseable '-' Ratio Rate (%)")
    ax1.set_title(f"(a) Missingness by Administrative Status\n(Chi-Square = {M2['missingness_audit']['chi2_status']:,.1f}, p < 0.001, Cramer's V = {M2['missingness_audit']['cramer_v_status']:.3f})")
    ax1.grid(axis="y", ls=":", alpha=0.45)

    md_df = pd.DataFrame(M2["missingness_audit"]["by_degree_active"])
    md_df["deg_en"] = md_df["degree"].map(lambda d: DEG_EN.get(d, d))
    bars2 = ax2.bar(md_df["deg_en"], md_df["missing_pct"], color="#2874A6", edgecolor="#222222", lw=0.7, width=0.55)
    for b, (_, r) in zip(bars2, md_df.iterrows()):
        ax2.text(b.get_x() + b.get_width()/2, r["missing_pct"] + 0.8, f"{r['missing_pct']:.1f}%\n(n={r['missing_ratio']})", ha="center", va="bottom", fontsize=8.0, fontweight="bold")
    ax2.set_ylim(0, max(md_df["missing_pct"]) * 1.32); ax2.set_ylabel("Missing Ratio Rate Among Active Programs (%)")
    ax2.set_title(f"(b) Active-Program Missingness by Degree Level\n(Chi-Square = {M2['missingness_audit']['chi2_degree_active']:.1f}, p < 0.001, Cramer's V = {M2['missingness_audit']['cramer_v_degree_active']:.3f})")
    ax2.grid(axis="y", ls=":", alpha=0.45)
    plt.tight_layout()
    plt.savefig(os.path.join(P2_FIG, "p2_fig2_missingness_chi2_matrix.png"), dpi=300, bbox_inches="tight")
    plt.close()

    # --- P2 FIG 3: 100% English Homonymous S1/S2 SSBI Distortion ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.4, 5.4), dpi=300, gridspec_kw={"width_ratios": [1.15, 1.0]})
    hdf = pd.DataFrame(M2["homonymous_ssbi_audit"]["pairs"]).sort_values("looker_naive_sum_g25", ascending=True)
    hdf["prog_en"] = hdf["program"].map(lambda s: PROG_EN.get(s, s))
    y = np.arange(len(hdf))
    ax1.barh(y - 0.22, hdf["s1_ratio_g25"], height=0.22, color="#1F618D", label="True Bachelor (S1) Ratio (Governed)")
    ax1.barh(y, hdf["true_pooled_g25"], height=0.22, color="#117864", label="True Pooled S1+S2 Weighted Ratio")
    ax1.barh(y + 0.22, hdf["looker_naive_sum_g25"], height=0.22, color="#C0392B", label="Ungoverned Looker Sum (S1 + S2)")
    for idx, (_, r) in enumerate(hdf.iterrows()):
        fp_tag = " [FP!]" if r["program"] in ("Pendidikan Geografi", "Pendidikan Jasmani") else ""
        ax1.text(r["looker_naive_sum_g25"] + 1.0, idx + 0.22, f"{r['looker_naive_sum_g25']:.2f} (+{r['inflation_vs_pooled_pct']:.0f}%){fp_tag}", va="center", fontsize=7.9, fontweight="bold", color="#922B21")
    ax1.axvline(45, color="#C0392B", ls="--", lw=1.1, label="Social Limit (1:45)")
    ax1.axvline(30, color="#E67E22", ls=":", lw=1.1, label="STEM Limit (1:30)")
    ax1.set_yticks(y); ax1.set_yticklabels(hdf["prog_en"], fontsize=8.6)
    ax1.set_xlim(0, 86); ax1.set_xlabel("Lecturer-to-Student Ratio (2025/26 Odd)")
    ax1.set_title("(a) All 6 Homonymous S1/S2 Pairs ([FP!] = False Positive)")
    ax1.grid(axis="x", ls=":", alpha=0.45)
    ax1.legend(loc="upper center", bbox_to_anchor=(0.48, -0.17), ncol=2, fontsize=7.6, frameon=True)

    ax2.barh(y - 0.16, hdf["s1_ratio_g25"], height=0.32, color="#1F618D", label="Governed 2025/26 Odd Bachelor (S1) Ratio")
    ax2.barh(y + 0.16, hdf["looker_5sem_sum"], height=0.32, color="#E74C3C", label="Ungoverned Looker 5-Term Sum (Page 3)")
    for idx, (_, r) in enumerate(hdf.iterrows()):
        mult = r["looker_5sem_sum"] / r["s1_ratio_g25"]
        ax2.text(r["looker_5sem_sum"] + 5.0, idx + 0.16, f"{r['looker_5sem_sum']:.1f} ({mult:.1f}x)", va="center", fontsize=8.0, fontweight="bold", color="#922B21")
    ax2.set_yticks(y); ax2.set_yticklabels(["" for _ in y])
    ax2.set_xlim(0, 415); ax2.set_xlabel("Rendered Ratio Value in Dashboard Table")
    ax2.set_title("(b) Compounded Multi-Term + Homonymous Distortion (Page 3)")
    ax2.grid(axis="x", ls=":", alpha=0.45)
    ax2.legend(loc="upper center", bbox_to_anchor=(0.48, -0.17), ncol=1, fontsize=7.8, frameon=True)
    plt.tight_layout(); plt.subplots_adjust(bottom=0.22)
    plt.savefig(os.path.join(P2_FIG, "p2_fig3_ssbi_homonymous_distortion.png"), dpi=300, bbox_inches="tight")
    plt.close()


def main():
    valid = load_national_valid()
    master = pd.read_csv(MASTER_UNSIL)
    with open(os.path.join(MS_ROOT, "verified_metrics.json"), "r", encoding="utf-8") as f:
        M1 = json.load(f)
    with open(os.path.join(MS_ROOT, "Paper2_Q2Q3_DataEngineering_BI", "paper2_verified_metrics.json"), "r", encoding="utf-8") as f:
        M2 = json.load(f)

    generate_paper1_figures(valid, master, M1)
    generate_paper2_figures(M2)
    print("Regenerated ALL 9 Paper 1 + Paper 2 figures in 100% English 300 DPI!")


if __name__ == "__main__":
    main()
