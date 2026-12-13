# Artifact Evaluation & Reproducibility Guide (Papers 1, 2, and 3)

This guide enables journal peer reviewers, conference artifact-evaluation committees, and graduate admissions reviewers to reproduce every table, figure, statistical test, ETL assertion, and optimization solver reported across our three Business Intelligence manuscripts.

## 1. Environment Setup (Windows, macOS, or Linux)

```bash
git clone https://github.com/fauzinoorsyabani/Tugas-Akhir.git
cd Tugas-Akhir
pip install -r requirements.txt
```

## 2. Claim-to-Code Reproduction Matrix

| Manuscript | Claims, Tables & Figures Covered | Exact Reproducing Command | Automated Pytest Verification |
| :--- | :--- | :--- | :--- |
| **Paper 1** *(Scopus Q1 / AJSTD Q4)* | 44 PTN-BLU raw ETL audit (`16,564 -> 12,181`), 42-institution macro-micro masking (`57.14%` >1:30; `35.71%` dual-threshold; `+263` hires), `256.01%` non-additive error, Kruskal-Wallis ($H=899.52$), UNSIL Mann-Whitney ($U=5{,}692.5$), Friedman ($\chi^2=16.03$), Figures 1–6 | `python Scripts/Scopus_Analytics/run_national_benchmark.py`<br>`python Scripts/Scopus_Analytics/generate_all_journal_figures.py` | `test_paper1_national_masking_and_unsil_stats` |
| **Paper 2** *(Scopus Q2/Q3 Data Engineering & SSBI)* | 43/44 Single-Site Scraper Calibration Fallacy (`98.79%` drift), 6-pattern `Alih Bentuk` collision taxonomy (`652` keys), Chi-Square MCAR rejection ($\chi^2=9{,}463.43$, $V=0.7717$), Star Schema Kendall $\tau=1.00$ & 0-orphan remediation, 6-pair homonymous Looker Studio benchmark (`33.3%` false-positive rate), Figures 1–3 | `python Scripts/run_etl.py`<br>`python Scripts/Scopus_Analytics/run_etl_ssbi_audit.py`<br>`python Scripts/Scopus_Analytics/generate_all_journal_figures.py` | `test_governed_star_schema_integrity`<br>`test_paper2_etl_corruption_and_ssbi_false_positives` |
| **Paper 3** *(IEEE Xplore 2-Col Conference)* | Multi-Objective Constrained Lecturer Allocation Problem (MOCLAP): `DP-MaxCompliance`, `DP-MaxStudents`, `Convex-MinOverload`, `VPI-SeverityFirst`, `Baseline-Single45` across 14 PTN-BLU (`41` programs, `37,846` students, $B=10\dots263$) & UNSIL ($B=3\dots21$), Figures 1–2 | `python Scripts/Scopus_Analytics/run_moclap_solvers.py` | `test_paper3_moclap_exact_solvers` |
| **Submission QA & Packaging** | 0 em-dashes, 0 banned AI buzzwords, 0 defensive phrases, 0 orphan citations, 0 double-blind leaks, `<2%` COPE cross-paper 6-gram overlap, all 21 English 300 DPI PNGs, and 3 verified Overleaf `.zip` bundles | `python Scripts/Scopus_Analytics/audit_manuscripts.py`<br>`python Scripts/Scopus_Analytics/build_overleaf_bundles.py` | `test_all_english_300dpi_figures_exist`<br>`test_manuscript_zero_error_and_cope_originality`<br>`test_overleaf_zip_bundles_integrity` |

## 3. One-Command Full Verification (Identical to GitHub Actions CI)

```bash
pytest -v tests/test_bi_reproducibility.py
```

All 7 tests execute deterministically in under 5 seconds on standard hardware and run automatically on Ubuntu Linux via `.github/workflows/ci_reproducibility.yml` upon every push to `main`.
