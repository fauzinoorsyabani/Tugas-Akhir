"""
Automated Reproducibility & Scientific Integrity Test Suite (GitHub Actions CI)
===============================================================================
Verifies every headline empirical claim across Papers 1, 2, and 3 directly
against raw PDDikti data, the governed Kimball Star Schema, MOCLAP solvers,
all 21 English 300 DPI figures, 0-error manuscript quality gates, and
1-click Overleaf ZIP submission bundles.
"""

import os
import re
import sys
import zipfile
import pandas as pd
from scipy.stats import kendalltau

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(PROJECT_ROOT, "Scripts"))
sys.path.insert(0, os.path.join(PROJECT_ROOT, "Scripts", "Scopus_Analytics"))

from run_etl import run_etl
from run_national_benchmark import run_benchmark
from run_etl_ssbi_audit import run_audit
from audit_manuscripts import audit_all_papers
from run_moclap_solvers import (
    load_national_violating_items,
    load_unsil_violating_items,
    solve_dp_max_compliance,
    solve_dp_max_students,
    solve_convex_min_overload,
    solve_baseline_single45,
)


def test_governed_star_schema_integrity():
    run_etl()
    schema_dir = os.path.join(PROJECT_ROOT, "Data", "Star_Schema")
    dim_w = pd.read_csv(os.path.join(schema_dir, "Dim_Waktu.csv"))
    dim_p = pd.read_csv(os.path.join(schema_dir, "Dim_Prodi.csv"))
    fact = pd.read_csv(os.path.join(schema_dir, "Fact_Kapasitas_Pendidikan.csv"))

    assert len(set(fact["id_prodi"].astype(str)) - set(dim_p["id_prodi"].astype(str))) == 0
    assert len(dim_p) == 41

    tau, _ = kendalltau(dim_w["id_waktu"], dim_w["chrono_rank"])
    assert abs(tau - 1.0) < 1e-9


def test_paper1_national_masking_and_unsil_stats():
    s = run_benchmark()
    assert s["valid_active_rows"] == 12181
    assert s["n_institutions_g25"] == 42
    assert s["macro_le_30_count"] == 42
    assert s["national_weighted_g25"] == 11.53
    assert s["masked_gt30_pct"] == 57.14
    assert s["masked_gt45_pct"] == 16.67
    assert s["median_agg_err_pct"] == 9.66
    assert s["max_agg_err_pct"] == 256.01
    assert s["kw_deg_H"] == 899.52
    assert s["unsil_mwu_U"] == 5692.5
    assert s["unsil_friedman_n"] == 31
    assert s["unsil_friedman_chi2"] == 16.03


def test_paper2_etl_corruption_and_ssbi_false_positives():
    s = run_audit()
    assert s["raw_rows"] == 16564
    assert s["dom_drift_pct"] == 98.79
    assert s["insts_100pct_drift"] == 43
    assert s["insts_0pct_drift"] == 1
    assert s["excess_collision_rows"] == 672
    assert s["chi2_status"] > 9000.0
    assert s["cramer_v_status"] > 0.75
    assert s["chi2_degree"] > 500.0
    assert s["homonymous_pairs"] == 6
    assert s["false_positive_pairs"] == 2


def test_paper3_moclap_exact_solvers():
    nat = load_national_violating_items()
    assert len(nat) == 41
    assert sum(x["M"] for x in nat) == 37846
    assert sum(x["need"] for x in nat) == 263

    assert solve_dp_max_compliance(nat, 100)["cleared"] == 33
    assert solve_dp_max_students(nat, 100)["students_cleared"] == 26458
    assert solve_convex_min_overload(nat, 100)["overload_red_pct"] == 73.69
    assert solve_baseline_single45(nat, 263)["cleared"] == 12

    unsil = load_unsil_violating_items()
    assert len(unsil) == 7
    assert sum(x["need"] for x in unsil) == 21
    assert solve_dp_max_compliance(unsil, 8)["students_cleared"] == 4406


def test_all_english_300dpi_figures_exist():
    viz_dir = os.path.join(PROJECT_ROOT, "Outputs", "Visualizations")
    ms_dir = os.path.join(PROJECT_ROOT, "Skripsi", "Jurnal", "Publikasi_Jurnal_AJSTD", "Scopus_BI_Manuscript")
    expected = [
        os.path.join(viz_dir, "viz_institusi.png"),
        os.path.join(viz_dir, "heatmap_prodi_semester.png"),
        os.path.join(viz_dir, "bar_rasio_prodi_terbaru.png"),
        os.path.join(viz_dir, "line_tren_top5_bot5.png"),
        os.path.join(viz_dir, "dashboard_final.png"),
        os.path.join(viz_dir, "line_tren_sains_vs_sosial.png"),
        os.path.join(viz_dir, "grafik_mhs_unsil.png"),
        os.path.join(viz_dir, "grafik_dosen_unsil.png"),
        os.path.join(viz_dir, "grafik_rasio_unsil.png"),
        os.path.join(viz_dir, "grafik_top10_rasio_prodi.png"),
        os.path.join(ms_dir, "figures", "fig1_bi_architecture.png"),
        os.path.join(ms_dir, "figures", "fig2_national_masking_effect.png"),
        os.path.join(ms_dir, "figures", "fig3_national_longitudinal_degree.png"),
        os.path.join(ms_dir, "figures", "fig4_unsil_compliance_heatmap.png"),
        os.path.join(ms_dir, "figures", "fig5_unsil_disparity_prescriptive.png"),
        os.path.join(ms_dir, "figures", "fig6_looker_dashboard_composite.png"),
        os.path.join(ms_dir, "Paper2_Q2Q3_DataEngineering_BI", "figures", "p2_fig1_corruption_collision_taxonomy.png"),
        os.path.join(ms_dir, "Paper2_Q2Q3_DataEngineering_BI", "figures", "p2_fig2_missingness_chi2_matrix.png"),
        os.path.join(ms_dir, "Paper2_Q2Q3_DataEngineering_BI", "figures", "p2_fig3_ssbi_homonymous_distortion.png"),
        os.path.join(ms_dir, "Paper3_IEEE_Conference_Optimization", "figures", "p3_fig1_national_moclap_frontier.png"),
        os.path.join(ms_dir, "Paper3_IEEE_Conference_Optimization", "figures", "p3_fig2_unsil_algorithm_comparison.png"),
    ]
    for fp in expected:
        assert os.path.exists(fp), f"Missing figure: {fp}"
        assert os.path.getsize(fp) > 50_000, f"Figure unexpectedly small (<50KB): {fp}"


def test_manuscript_zero_error_and_cope_originality():
    res = audit_all_papers(strict=True)
    for pair, pct in res["overlaps"].items():
        assert pct < 2.0, f"COPE overlap violation: {pair} = {pct}%"


def test_overleaf_zip_bundles_integrity():
    zdir = os.path.join(
        PROJECT_ROOT, "Skripsi", "Jurnal", "Publikasi_Jurnal_AJSTD",
        "Scopus_BI_Manuscript", "Overleaf_Bundles",
    )
    bundles = [
        ("Paper1_SpringerNature_EAIT_Official_snjnl.zip", 6, ["sn-jnl.cls", "sn-basic.bst", "sn-apacite.bst", "sn-bibliography.bib"]),
        ("Paper1_AJSTD_Overleaf_Bundle.zip", 6, []),
        ("Paper2_SpringerNature_ISeB_Official_snjnl.zip", 3, ["sn-jnl.cls", "sn-basic.bst", "sn-apacite.bst", "sn-bibliography.bib"]),
        ("Paper2_Springer_JIOS_Overleaf_Bundle.zip", 3, ["sn-jnl.cls", "sn-basic.bst", "sn-bibliography.bib"]),
        ("Paper3_IEEEtran_Overleaf_Bundle.zip", 2, ["IEEEtran.cls", "IEEEtran.bst"]),
    ]
    for zname, min_figs, req_assets in bundles:
        zp = os.path.join(zdir, zname)
        assert os.path.exists(zp), f"Missing Overleaf ZIP bundle: {zp}"
        with zipfile.ZipFile(zp, "r") as zf:
            names = set(zf.namelist())
            assert "main.tex" in names
            for asset in req_assets:
                assert asset in names, f"{zname} missing official publisher asset {asset}"
            tex_src = zf.read("main.tex").decode("utf-8")
            assert len(re.findall(r"\*\*[^*\n]{2,80}\*\*", tex_src)) == 0, f"{zname} has leaked Markdown **"
            refs = re.findall(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}", tex_src)
            assert len(refs) == min_figs
            for rf in refs:
                assert rf in names, f"{zname} missing referenced image {rf}"


def test_official_publisher_submission_packages():
    """Verify official AJSTD, JIOS (B5 Charis SIL), Springer Nature sn-jnl, and IEEE A4 deliverables."""
    off = os.path.join(
        PROJECT_ROOT, "Skripsi", "Jurnal", "Publikasi_Jurnal_AJSTD",
        "Scopus_BI_Manuscript", "Official_Submissions",
    )
    required = [
        os.path.join(off, "Paper1_AJSTD_EditorialManager", "01_AJSTD_Title_Page.docx"),
        os.path.join(off, "Paper1_AJSTD_EditorialManager", "02_AJSTD_Main_Manuscript_TextOnly.docx"),
        os.path.join(off, "Paper1_AJSTD_EditorialManager", "03_AJSTD_Tables_Separate.docx"),
        os.path.join(off, "Paper1_AJSTD_EditorialManager", "04_AJSTD_Cover_Letter.docx"),
        os.path.join(off, "Paper1_SpringerNature_EAIT_LaTeX", "sn-jnl.cls"),
        os.path.join(off, "Paper1_SpringerNature_EAIT_LaTeX", "sn-bibliography.bib"),
        os.path.join(off, "Paper2_JIOS_ScholarOne", "01_JIOS_Paper2_Title_Page.docx"),
        os.path.join(off, "Paper2_JIOS_ScholarOne", "02_JIOS_Paper2_Anonymized_Manuscript.docx"),
        os.path.join(off, "Paper2_JIOS_ScholarOne", "JIOS_Paper2_ScholarOne_Upload.zip"),
        os.path.join(off, "Paper2_SpringerNature_ISeB_LaTeX", "sn-jnl.cls"),
        os.path.join(off, "Paper2_SpringerNature_ISeB_LaTeX", "sn-bibliography.bib"),
        os.path.join(off, "Paper3_IEEE_Conference", "03_Paper3_IEEE_A4_Official_Format.docx"),
        os.path.join(off, "Paper3_IEEE_Conference", "IEEEtran.cls"),
    ]
    for p in required:
        assert os.path.isfile(p) and os.path.getsize(p) > 2000, f"Missing/empty official submission file: {p}"
    with zipfile.ZipFile(os.path.join(off, "Paper2_JIOS_ScholarOne", "JIOS_Paper2_ScholarOne_Upload.zip")) as zf:
        znames = set(zf.namelist())
        for req_f in [
            "01_JIOS_Paper2_Title_Page.docx",
            "01_JIOS_Paper2_Title_Page.pdf",
            "02_JIOS_Paper2_Anonymized_Manuscript.docx",
            "02_JIOS_Paper2_Anonymized_Manuscript.pdf",
        ]:
            assert req_f in znames, f"JIOS upload ZIP missing {req_f}"
