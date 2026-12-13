# Higher Education Capacity Governance Business Intelligence & Dimensional Data Warehouse (Indonesia PTN-BLU & Universitas Siliwangi)

[![BI Reproducibility & ETL Integrity CI](https://github.com/fauzinoorsyabani/Tugas-Akhir/actions/workflows/ci_reproducibility.yml/badge.svg)](https://github.com/fauzinoorsyabani/Tugas-Akhir/actions/workflows/ci_reproducibility.yml)
[![Python 3.11+](https://img.shields.io/badge/Python-3.11+-blue.svg?style=flat-square&logo=python&logoColor=white)](https://www.python.org)
[![Kimball Star Schema](https://img.shields.io/badge/Data_Warehouse-Kimball_Star_Schema-117864.svg?style=flat-square)](#)
[![Looker Studio](https://img.shields.io/badge/BI_Dashboard-Google_Looker_Studio-1F618D.svg?style=flat-square&logo=google&logoColor=white)](https://lookerstudio.google.com)
[![Scopus & IEEE Portfolio](https://img.shields.io/badge/Research_Output-3_Scopus_%2F_IEEE_Papers-922B21.svg?style=flat-square)](#research-publication-portfolio)

An end-to-end, reproducible **Business Intelligence (BI)**, **Dimensional Data Warehousing**, and **Prescriptive Decision Support System (DSS)** repository built atop Indonesia's National Higher Education Database (**PDDikti**). Spanning **44 Indonesian Public Service Agency (PTN-BLU) institutions** (**16,564 raw program-semester records**; **12,181 verified active observations** across **42 institutions**) over five consecutive semesters (`2023/24 Odd` to `2025/26 Odd`) alongside a governed institutional Kimball Star Schema deployment at **Universitas Siliwangi (UNSIL)**, this codebase verifies every statistical, data-quality, and optimization claim via automated **GitHub Actions CI**.

---

## Core Scientific & Engineering Highlights

1. **Deterministic Non-API ETL Quality Gate (44 PTN-BLU):** Intercepts `98.79%` binary DOM header drift (`43/44` campuses — *Single-Site Scraper Calibration Fallacy*), `100` exact duplicates, `652` composite-key collisions (`672` excess rows, `78.07%` driven by `Alih Bentuk` restructuring), and `4,280` unparseable `"-"` ratios (`25.84%`; MCAR rejected at $\chi^2 = 9{,}463.43$, Cramér's $V = 0.7717$).
2. **Macro-Micro Aggregation Masking Proof:** Although **100.0% (42/42)** of benchmarked PTN-BLU institutions maintain compliant macro ratios $\le 30$ in `2025/26 Odd` (national weighted ratio `11.53`, Gini `0.5006`), **57.14% (24/42)** hold programs exceeding `1:30` and **35.71% (15/42)** conceal verified statutory dual-threshold breaches (`42` programs; `+100.0%` over uniform `1:45` auditing), requiring **+263 targeted lecturer hires nationwide** (`73.8%` STEM/Health). Naive unweighted averaging produces up to **256.01% distortion**.
3. **Governed Kimball Star Schema & Self-Service BI Remediation:** Fixes alphabetical `Dim_Waktu` ordering (Kendall $\tau: 0.40 \to 1.00$ via `YYYY{1|2}` keys), resolves orphan foreign key `74202` (`41/41` PK coverage), enforces composite `Prodi_Jenjang` entity keys (eliminating `+47.76%` homonymous S1/S2 distortion and `33.3%` false-positive Looker Studio compliance alerts), and embeds a 6-rule blocking ETL assertion suite.
4. **Sub-4-Millisecond Exact Prescriptive Optimization (MOCLAP):** Benchmarks exact 0-1 Knapsack Dynamic Programming (`DP-MaxCompliance`, `DP-MaxStudents`) and provably optimal separable convex marginal minimization (`Convex-MinOverload`) across 14 violating PTN-BLU institutions (`41` programs, `37,846` students, $B = 10 \dots 263$) and UNSIL (`7` programs, `6,844` students, $B = 3 \dots 21$).

---

## Research Publication Portfolio (3 Distinct COPE-Compliant Manuscripts)

All manuscripts, 100% English 300 DPI figures, Word `.docx`, Overleaf `.tex`, official two-column `IEEEtran`, cover letters, and **63 live-verified Crossref/OpenAlex/IEEE Xplore/Scite.ai/SciSpace references** (including 13 IEEE Xplore `10.1109/*` works) are archived in [`Skripsi/Jurnal/Publikasi_Jurnal_AJSTD/Scopus_BI_Manuscript/`](Skripsi/Jurnal/Publikasi_Jurnal_AJSTD/Scopus_BI_Manuscript/):

| Paper | Specific BI / IS Niche | Recommended Free ($0 APC) Scopus / IEEE Targets | Ready-to-Submit Artifacts |
| :--- | :--- | :--- | :--- |
| **Paper 1** | Higher Education Capacity Governance, Macro-Micro Ecological Fallacy & Dual-Threshold BI | *Education and Information Technologies* (Springer, Q1 $0 Sub.), *Journal of Decision Systems* (T&F, Q1 $0), *AJSTD* (Q4 Diamond OA $0) | `01_Title_Page_AJSTD_Scopus.docx`, `06_Manuscript_Submission_Ready.docx`, `05_Manuscript_AJSTD_Overleaf.tex` |
| **Paper 2** | Non-API Public Registry ETL Quality, Non-MCAR Missingness & Self-Service BI Semantic Audit | *ACM JDIQ* (Q1/Q2 $0 Sub.), *Information Systems and e-Business Management* (Springer, Q2 $0), *IJISPM* (Q2 Diamond OA), *JIOS* (Q3 Diamond OA) | `Paper2_Q2Q3_DataEngineering_BI/04_Paper2_Submission_Ready.docx`, `03_Paper2_Overleaf_Springer_JIOS.tex` |
| **Paper 3** | Exact Dynamic Programming & Convex Marginal Solvers for Constrained Faculty Allocation (MOCLAP) | *EECSI / ISRITI / ICoSDIA / ICICoS* (IEEE Xplore Scopus Conferences) & *IEEE Trans. Engineering Management / Systems Journal* (Q1 $0 Sub.) | `Paper3_IEEE_Conference_Optimization/02_Paper3_IEEEtran_Overleaf.tex`, `03_Paper3_IEEE_TwoColumn_Word.docx` |

---

## Quick Reproduction (Local & CI)

```bash
git clone https://github.com/fauzinoorsyabani/Tugas-Akhir.git
cd Tugas-Akhir
pip install -r requirements.txt

# 1. Run governed Kimball Star Schema ETL, 6-rule assertions & all 10 English 300 DPI thesis charts
python Scripts/run_pipeline.py

# 2. Reproduce all 3 Scopus/IEEE papers' analytics and regenerate all 100% English 300 DPI journal figures
python Scripts/Scopus_Analytics/run_national_benchmark.py
python Scripts/Scopus_Analytics/run_etl_ssbi_audit.py
python Scripts/Scopus_Analytics/run_moclap_solvers.py
python Scripts/Scopus_Analytics/generate_all_journal_figures.py

# 3. Execute automated reproducibility test suite
pytest -v tests/test_bi_reproducibility.py
```

---

## Statutory Threshold Reference (Indonesia)

Under **Permenristekdikti No. 2/2016** and **Permenristekdikti No. 51/2018** (operating within **Permendikbud No. 3/2020** and **Permendikbudristek No. 53/2023**):
- **STEM, Engineering, Computing, Agriculture, Architecture & Health Sciences:** Maximum **1:30** (`jumlah_mahasiswa / jumlah_dosen_penghitung_rasio`).
- **Social Sciences, Humanities, Economics, Business, Law & Education:** Maximum **1:45**.

---

## Authors & Academic Attribution
- **First Author / Developer:** Fauzi Noorsyabani (NPM `227007042`, `career.fauzinoorsyabani@gmail.com`)
- **Thesis Advisor I / Co-Author:** Dr. Ir. Acep Irham Gufroni, S.Kom., M.Eng., IPM., ASEAN Eng.
- **Thesis Advisor II / Co-Author:** Ir. Andi Nur Rachman, M.T.
- **Thesis Examiners:** Ir. Cecep Muhamad Sidik R., M.T. & Irfan Nafis Sjamsuddin, S.T., M.Kom.
- **Affiliation:** Department of Information Systems, Faculty of Engineering, Universitas Siliwangi, Tasikmalaya 46196, West Java, Indonesia.
