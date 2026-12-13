"""
Automated Reproducibility & Scientific Integrity Test Suite (GitHub Actions CI)
===============================================================================
Verifies every headline empirical claim across Papers 1, 2, and 3 directly
against raw PDDikti data, the governed Kimball Star Schema, and MOCLAP solvers.
"""

import os
import sys
import pandas as pd
from scipy.stats import kendalltau

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(PROJECT_ROOT, "Scripts"))
sys.path.insert(0, os.path.join(PROJECT_ROOT, "Scripts", "Scopus_Analytics"))

from run_etl import run_etl
from run_national_benchmark import run_benchmark
from run_etl_ssbi_audit import run_audit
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

    # 0 orphan foreign keys
    assert len(set(fact["id_prodi"].astype(str)) - set(dim_p["id_prodi"].astype(str))) == 0
    assert len(dim_p) == 41

    # Strict chronological monotonicity (Kendall tau = 1.0)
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

    r_comp = solve_dp_max_compliance(nat, 100)
    r_stud = solve_dp_max_students(nat, 100)
    r_conv = solve_convex_min_overload(nat, 100)
    r_base = solve_baseline_single45(nat, 263)

    assert r_comp["cleared"] == 33
    assert r_stud["students_cleared"] == 26458
    assert r_conv["overload_red_pct"] == 73.69
    assert r_base["cleared"] == 12

    unsil = load_unsil_violating_items()
    assert len(unsil) == 7
    assert sum(x["need"] for x in unsil) == 21
    assert solve_dp_max_compliance(unsil, 8)["students_cleared"] == 4406
