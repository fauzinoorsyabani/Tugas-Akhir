"""
Publication-Grade English Visualization Suite (300 DPI, Scopus Q1-Q4 Ready)
===========================================================================
Generates six core institutional figures in Outputs/Visualizations/ from the
governed master_looker_unsil.csv dataset, enforcing:
  - 100% English academic titles, axes, legends, and program labels
  - Non-additive weighted institutional ratio (SUM(M) / SUM(D))
  - Composite (Program, Degree) entity separation preventing S1/S2 collapse
  - Statutory dual-threshold annotations (1:30 STEM vs. 1:45 Social/Humanities;
    Permenristekdikti No. 2/2016 & No. 51/2018)
  - Nonparametric Mann-Whitney U statistical annotation
"""

import os
import warnings
import numpy as np
import pandas as pd
from scipy.stats import mannwhitneyu
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import seaborn as sns

warnings.filterwarnings("ignore")

SCRIPT_DIR = os.path.abspath(os.path.dirname(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, ".."))
PATH_MASTER = os.path.join(PROJECT_ROOT, "Data", "Processed", "master_looker_unsil.csv")
PATH_VIZ = os.path.join(PROJECT_ROOT, "Outputs", "Visualizations")
os.makedirs(PATH_VIZ, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9.5,
    "axes.titlesize": 11.0,
    "axes.titleweight": "bold",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "figure.dpi": 300,
})

PERIOD_ORDER = ["2023/24 Odd", "2023/24 Even", "2024/25 Odd", "2024/25 Even", "2025/26 Odd"]


def generate_visualizations():
    df = pd.read_csv(PATH_MASTER)
    df["period_en"] = pd.Categorical(df["period_en"], categories=PERIOD_ORDER, ordered=True)
    df = df.sort_values(["id_waktu_sort", "prodi_jenjang_en"])
    valid = df[df["nilai_rasio"].notna()].copy()

    print(f"Loaded governed dataset: {len(df)} rows | {valid['prodi_jenjang_en'].nunique()} active programs | {len(valid)} valid observations")

    # Institutional weighted summary per semester
    inst = valid.groupby("period_en", observed=True).agg(
        total_students=("jumlah_mahasiswa", "sum"),
        ratio_lecturers=("jumlah_dosen_penghitung_rasio", "sum"),
        unweighted_mean=("nilai_rasio", "mean"),
    ).reset_index()
    inst["weighted_ratio"] = inst["total_students"] / inst["ratio_lecturers"]

    # -------------------------------------------------------------------------
    # FIGURE 1: Institutional Capacity Trajectory (3-Panel, Weighted vs Unweighted)
    # -------------------------------------------------------------------------
    fig, axes = plt.subplots(1, 3, figsize=(15.5, 4.8), dpi=300)
    fig.suptitle("Institutional Capacity Trajectory: Universitas Siliwangi (2023/24 Odd to 2025/26 Odd)", fontsize=12.5, fontweight="bold", y=1.02)

    x = np.arange(len(inst))
    ax = axes[0]
    ax.plot(x, inst["weighted_ratio"], marker="o", color="#1F618D", lw=2.4, ms=7, label="Weighted Macro Ratio (Sum M / Sum D)")
    ax.plot(x, inst["unweighted_mean"], marker="s", color="#7F8C8D", lw=1.6, ls="--", ms=5.5, label="Unweighted Program Mean")
    ax.axhline(45, color="#C0392B", ls="--", lw=1.3, label="Social/Humanities Limit (1:45)")
    ax.axhline(30, color="#E67E22", ls=":", lw=1.3, label="STEM/Health Limit (1:30)")
    for i, v in enumerate(inst["weighted_ratio"]):
        ax.annotate(f"{v:.2f}", (i, v), xytext=(0, 8), textcoords="offset points", ha="center", fontsize=8.5, fontweight="bold", color="#1F618D")
    ax.set_title("(a) Weighted Institutional Ratio")
    ax.set_ylabel("Students per Ratio-Eligible Lecturer")
    ax.set_xticks(x); ax.set_xticklabels(PERIOD_ORDER, rotation=22, ha="right")
    ax.set_ylim(18, 49)
    ax.legend(fontsize=7.4, loc="upper right", frameon=True)
    ax.grid(True, ls=":", alpha=0.45)

    ax = axes[1]
    bars = ax.bar(x, inst["total_students"], color="#2E86C1", edgecolor="#222222", lw=0.6, width=0.58)
    for b, v in zip(bars, inst["total_students"]):
        ax.text(b.get_x() + b.get_width()/2, v + 350, f"{int(v):,}", ha="center", va="bottom", fontsize=8.5, fontweight="bold")
    ax.set_title("(b) Active Student Enrollment")
    ax.set_ylabel("Active Students (Headcount)")
    ax.set_xticks(x); ax.set_xticklabels(PERIOD_ORDER, rotation=22, ha="right")
    ax.set_ylim(0, inst["total_students"].max() * 1.16)
    ax.grid(axis="y", ls=":", alpha=0.45)

    ax = axes[2]
    bars = ax.bar(x, inst["ratio_lecturers"], color="#117864", edgecolor="#222222", lw=0.6, width=0.58)
    for b, v in zip(bars, inst["ratio_lecturers"]):
        ax.text(b.get_x() + b.get_width()/2, v + 12, f"{int(v):,}", ha="center", va="bottom", fontsize=8.5, fontweight="bold")
    ax.set_title("(c) Ratio-Eligible Permanent Lecturers")
    ax.set_ylabel("Ratio-Eligible Lecturers (Count)")
    ax.set_xticks(x); ax.set_xticklabels(PERIOD_ORDER, rotation=22, ha="right")
    ax.set_ylim(0, inst["ratio_lecturers"].max() * 1.16)
    ax.grid(axis="y", ls=":", alpha=0.45)

    plt.tight_layout()
    plt.savefig(os.path.join(PATH_VIZ, "viz_institusi.png"), dpi=300, bbox_inches="tight")
    plt.close()

    # -------------------------------------------------------------------------
    # FIGURE 2: Full English Program x Semester Dual-Threshold Compliance Heatmap
    # -------------------------------------------------------------------------
    valid["disc_short"] = np.where(valid["discipline_en"] == "STEM", "STEM", "Soc")
    valid["prog_lbl"] = valid["program_name_en"] + " (" + valid["jenjang"] + ", " + valid["disc_short"] + ")"
    piv = valid.pivot_table(index="prog_lbl", columns="period_en", values="nilai_rasio", observed=True)[PERIOD_ORDER]
    piv["sort_k"] = piv["2025/26 Odd"].fillna(piv.mean(axis=1))
    piv = piv.sort_values("sort_k", ascending=False).drop(columns=["sort_k"])

    lim_map = valid.set_index("prog_lbl")["statutory_limit"].to_dict()
    annot = piv.copy().astype(object)
    for r_lbl in piv.index:
        lim = lim_map.get(r_lbl, 45.0)
        for c_lbl in piv.columns:
            v = piv.loc[r_lbl, c_lbl]
            annot.loc[r_lbl, c_lbl] = "N/A" if pd.isna(v) else (f"{v:.1f}*" if v > lim else f"{v:.1f}")

    fig, ax = plt.subplots(figsize=(11.2, max(10.5, len(piv) * 0.34)), dpi=300)
    sns.heatmap(piv, annot=annot, fmt="", cmap="YlOrRd", vmin=0, vmax=60,
                linewidths=0.5, linecolor="white",
                cbar_kws={"label": "Lecturer-to-Student Ratio (Students per Lecturer)"},
                annot_kws={"size": 8.0, "weight": "bold"}, ax=ax)
    ax.set_title("Program-Level Lecturer-to-Student Ratio Matrix Across Five Semesters (Universitas Siliwangi)\n* Indicates Statutory Dual-Threshold Breach (STEM > 1:30; Social/Humanities > 1:45)", fontsize=11, fontweight="bold", pad=12)
    ax.set_xlabel("Reporting Semester")
    ax.set_ylabel("Study Program (Degree Level, Disciplinary Cluster)")
    ax.tick_params(axis="x", rotation=15)
    plt.tight_layout()
    plt.savefig(os.path.join(PATH_VIZ, "heatmap_prodi_semester.png"), dpi=300, bbox_inches="tight")
    plt.close()

    # -------------------------------------------------------------------------
    # FIGURE 3: Dual-Threshold Program Ranking Bar Chart (2025/26 Odd)
    # -------------------------------------------------------------------------
    g25 = valid[valid["period_en"] == "2025/26 Odd"].sort_values("nilai_rasio", ascending=True).copy()
    fig, ax = plt.subplots(figsize=(11.0, max(9.5, len(g25) * 0.30)), dpi=300)
    bar_cols = [
        "#C0392B" if r["is_violating"] else ("#E67E22" if r["nilai_rasio"] > 0.85 * r["statutory_limit"] else "#1F618D")
        for _, r in g25.iterrows()
    ]
    bars = ax.barh(g25["prog_lbl"], g25["nilai_rasio"], color=bar_cols, edgecolor="#222222", lw=0.45)
    ax.axvline(45, color="#C0392B", ls="--", lw=1.6, label="Social/Humanities Ceiling (1:45) — Permenristekdikti No. 2/2016")
    ax.axvline(30, color="#E67E22", ls=":", lw=1.6, label="STEM/Health Ceiling (1:30) — Permenristekdikti No. 2/2016")
    for b, (_, r) in zip(bars, g25.iterrows()):
        tag = f"  (+{int(r['min_lecturers_needed'])} hire{'s' if r['min_lecturers_needed']>1 else ''})" if r["is_violating"] else ""
        ax.text(r["nilai_rasio"] + 0.5, b.get_y() + b.get_height()/2, f"{r['nilai_rasio']:.2f}{tag}",
                va="center", fontsize=7.8, fontweight="bold" if r["is_violating"] else "normal",
                color="#922B21" if r["is_violating"] else "#222222")
    ax.set_xlim(0, 65)
    ax.set_xlabel("Lecturer-to-Student Ratio (Students per Ratio-Eligible Lecturer)")
    ax.set_ylabel("Study Program (Degree Level, Disciplinary Cluster)")
    ax.set_title("Program-Level Statutory Dual-Threshold Compliance Audit (2025/26 Odd, N = 37 Active Programs)")
    ax.grid(axis="x", ls=":", alpha=0.45)
    ax.legend(loc="lower right", fontsize=8.0, frameon=True)
    plt.tight_layout()
    plt.savefig(os.path.join(PATH_VIZ, "bar_rasio_prodi_terbaru.png"), dpi=300, bbox_inches="tight")
    plt.close()

    # -------------------------------------------------------------------------
    # FIGURE 4: Longitudinal Extremes — Top 5 Highest vs. Bottom 5 Lowest Burden
    # -------------------------------------------------------------------------
    top5 = g25.nlargest(5, "nilai_rasio")["prog_lbl"].tolist()
    bot5 = g25.nsmallest(5, "nilai_rasio")["prog_lbl"].tolist()
    fig, axes = plt.subplots(1, 2, figsize=(14.0, 5.2), dpi=300)
    for ax, grp, ttl, pal in [
        (axes[0], top5, "(a) Top 5 Highest-Burden Study Programs", ["#922B21", "#C0392B", "#E74C3C", "#D35400", "#E67E22"]),
        (axes[1], bot5, "(b) Bottom 5 Lowest-Burden Study Programs", ["#1B4F72", "#2874A6", "#3498DB", "#117864", "#1ABC9C"]),
    ]:
        for col, plbl in zip(pal, grp):
            sub = valid[valid["prog_lbl"] == plbl].sort_values("id_waktu_sort")
            ax.plot(sub["period_en"].astype(str), sub["nilai_rasio"], marker="o", lw=2.0, color=col, label=plbl)
        ax.axhline(45, color="#C0392B", ls="--", lw=1.2, label="Social Limit (1:45)")
        ax.axhline(30, color="#E67E22", ls=":", lw=1.2, label="STEM Limit (1:30)")
        ax.set_title(ttl)
        ax.set_ylabel("Lecturer-to-Student Ratio")
        ax.tick_params(axis="x", rotation=20)
        ax.grid(True, ls=":", alpha=0.45)
        ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.22), ncol=2, fontsize=7.5, frameon=True)
    fig.suptitle("Five-Semester Trajectory Comparison: Extreme Capacity Programs (Universitas Siliwangi)", fontsize=12.0, fontweight="bold")
    plt.tight_layout()
    plt.subplots_adjust(bottom=0.25)
    plt.savefig(os.path.join(PATH_VIZ, "line_tren_top5_bot5.png"), dpi=300, bbox_inches="tight")
    plt.close()

    # -------------------------------------------------------------------------
    # FIGURE 5: Executive Analytical Summary Dashboard (5-Panel, 300 DPI English)
    # -------------------------------------------------------------------------
    fig = plt.figure(figsize=(16.0, 15.5), dpi=300)
    fig.patch.set_facecolor("#FFFFFF")
    gs = gridspec.GridSpec(3, 2, figure=fig, hspace=0.45, wspace=0.56)
    fig.suptitle("Executive Capacity Governance Dashboard: Universitas Siliwangi (2023/24 Odd to 2025/26 Odd)", fontsize=14.5, fontweight="bold", y=0.985)

    ax1 = fig.add_subplot(gs[0, 0])
    ax1.plot(x, inst["weighted_ratio"], marker="o", color="#1F618D", lw=2.3, ms=7, label="Weighted Macro Ratio")
    ax1.axhline(45, color="#C0392B", ls="--", lw=1.3, label="Social Limit (1:45)")
    ax1.axhline(30, color="#E67E22", ls=":", lw=1.3, label="STEM Limit (1:30)")
    for i, v in enumerate(inst["weighted_ratio"]):
        ax1.annotate(f"{v:.2f}", (i, v), xytext=(0, 8), textcoords="offset points", ha="center", fontsize=8.5, fontweight="bold")
    ax1.set_title("(a) Institutional Weighted Ratio Trajectory")
    ax1.set_xticks(x); ax1.set_xticklabels(PERIOD_ORDER, rotation=20, ha="right")
    ax1.set_ylabel("Students / Lecturer"); ax1.set_ylim(18, 49); ax1.legend(fontsize=8); ax1.grid(ls=":", alpha=0.45)

    ax2 = fig.add_subplot(gs[0, 1])
    b2 = ax2.bar(x, inst["total_students"], color="#2E86C1", edgecolor="#222222", lw=0.6)
    for b, v in zip(b2, inst["total_students"]):
        ax2.text(b.get_x() + b.get_width()/2, v + 300, f"{int(v):,}", ha="center", fontsize=8.5, fontweight="bold")
    ax2.set_title("(b) Active Student Enrollment per Term")
    ax2.set_xticks(x); ax2.set_xticklabels(PERIOD_ORDER, rotation=20, ha="right")
    ax2.set_ylabel("Students"); ax2.set_ylim(0, inst["total_students"].max() * 1.15); ax2.grid(axis="y", ls=":", alpha=0.45)

    ax3 = fig.add_subplot(gs[1, 0])
    b3 = ax3.bar(x, inst["ratio_lecturers"], color="#117864", edgecolor="#222222", lw=0.6)
    for b, v in zip(b3, inst["ratio_lecturers"]):
        ax3.text(b.get_x() + b.get_width()/2, v + 12, f"{int(v):,}", ha="center", fontsize=8.5, fontweight="bold")
    ax3.set_title("(c) Ratio-Eligible Lecturers per Term")
    ax3.set_xticks(x); ax3.set_xticklabels(PERIOD_ORDER, rotation=20, ha="right")
    ax3.set_ylabel("Lecturers"); ax3.set_ylim(0, inst["ratio_lecturers"].max() * 1.15); ax3.grid(axis="y", ls=":", alpha=0.45)

    ax4 = fig.add_subplot(gs[1, 1])
    top10 = g25.nlargest(10, "nilai_rasio").iloc[::-1]
    c10 = ["#C0392B" if r["is_violating"] else "#1F618D" for _, r in top10.iterrows()]
    ax4.barh(top10["prog_lbl"], top10["nilai_rasio"], color=c10, edgecolor="#222222", lw=0.5)
    ax4.axvline(45, color="#C0392B", ls="--", lw=1.3, label="Social Limit (1:45)")
    ax4.axvline(30, color="#E67E22", ls=":", lw=1.3, label="STEM Limit (1:30)")
    ax4.set_title("(d) Top 10 Highest-Burden Programs (2025/26 Odd)")
    ax4.set_xlabel("Students / Lecturer"); ax4.legend(fontsize=7.8, loc="lower right"); ax4.grid(axis="x", ls=":", alpha=0.45)

    ax5 = fig.add_subplot(gs[2, :])
    piv12 = piv.head(12)
    ann12 = annot.head(12)
    sns.heatmap(piv12, annot=ann12, fmt="", cmap="YlOrRd", vmin=0, vmax=60,
                linewidths=0.5, linecolor="white", cbar_kws={"label": "Students / Lecturer", "shrink": 0.8},
                annot_kws={"size": 8.5, "weight": "bold"}, ax=ax5)
    ax5.set_title("(e) Five-Semester Compliance Matrix: Top 12 Study Programs (* = Dual-Threshold Breach)")
    ax5.set_xlabel("Reporting Semester"); ax5.set_ylabel("")
    plt.savefig(os.path.join(PATH_VIZ, "dashboard_final.png"), dpi=300, bbox_inches="tight")
    plt.close()

    # -------------------------------------------------------------------------
    # FIGURE 6: STEM vs. Social/Humanities Disciplinary Disparity (Mann-Whitney U)
    # -------------------------------------------------------------------------
    sains_vals = valid[valid["discipline_en"] == "STEM"]["nilai_rasio"]
    sos_vals = valid[valid["discipline_en"] == "Social/Humanities"]["nilai_rasio"]
    u_stat, p_val = mannwhitneyu(sos_vals, sains_vals, alternative="two-sided")
    r_rb = (2 * u_stat) / (len(sos_vals) * len(sains_vals)) - 1.0

    disc_tr = valid.groupby(["period_en", "discipline_en"], observed=True)["nilai_rasio"].mean().unstack()
    fig, ax = plt.subplots(figsize=(9.6, 5.4), dpi=300)
    ax.plot(x, disc_tr["Social/Humanities"], marker="o", color="#C0392B", lw=2.4, ms=7, label="Social/Humanities Mean (n = 16-20)")
    ax.plot(x, disc_tr["STEM"], marker="s", color="#1F618D", lw=2.4, ms=7, label="STEM/Health Mean (n = 16-17)")
    ax.plot(x, inst["weighted_ratio"], marker="^", color="#2C3E50", lw=1.7, ls="--", ms=6.5, label="Institutional Weighted Macro Ratio")
    ax.axhline(45, color="#C0392B", ls=":", lw=1.3, label="Statutory Social Limit (1:45)")
    ax.axhline(30, color="#1F618D", ls=":", lw=1.3, label="Statutory STEM Limit (1:30)")
    for i, (vs, vt) in enumerate(zip(disc_tr["Social/Humanities"], disc_tr["STEM"])):
        ax.annotate(f"{vs:.1f}", (i, vs), xytext=(0, 8), textcoords="offset points", ha="center", fontsize=8.5, fontweight="bold", color="#C0392B")
        ax.annotate(f"{vt:.1f}", (i, vt), xytext=(0, -14), textcoords="offset points", ha="center", fontsize=8.5, fontweight="bold", color="#1F618D")
    ax.text(0.03, 0.95, f"Mann-Whitney U (5 Semesters, N = {len(valid)}):\nU = {u_stat:,.1f}, p = {p_val:.2e}\nRank-biserial r = {r_rb:.3f}",
            transform=ax.transAxes, va="top", fontsize=8.3,
            bbox=dict(boxstyle="round,pad=0.35", fc="#F8F9F9", ec="#99A3A4", lw=0.8))
    ax.set_title("Disciplinary Capacity Disparity: Social/Humanities vs. STEM/Health (Universitas Siliwangi)")
    ax.set_ylabel("Lecturer-to-Student Ratio (Students per Lecturer)")
    ax.set_xticks(x); ax.set_xticklabels(PERIOD_ORDER, rotation=15)
    ax.set_ylim(11, 50)
    ax.grid(True, ls=":", alpha=0.45)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.17), ncol=2, fontsize=8.0, frameon=True)
    plt.tight_layout()
    plt.subplots_adjust(bottom=0.22)
    plt.savefig(os.path.join(PATH_VIZ, "line_tren_sains_vs_sosial.png"), dpi=300, bbox_inches="tight")
    plt.close()

    print("All 6 English 300 DPI institutional figures saved cleanly to:", PATH_VIZ)


if __name__ == "__main__":
    generate_visualizations()
