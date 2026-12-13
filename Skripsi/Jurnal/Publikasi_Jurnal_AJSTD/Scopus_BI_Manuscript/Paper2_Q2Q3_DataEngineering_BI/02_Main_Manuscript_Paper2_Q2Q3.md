# From Single-Site Scraper Calibration Fallacy to Semantic-Layer Distortion: An Empirical Data Quality Audit and Remediation Framework for Non-API Public Higher Education Business Intelligence Pipelines

## Abstract
Public administrative portals rarely expose documented analytical interfaces, forcing public-sector business intelligence pipelines to rely on automated web scraping and self-service visual dashboards. When these pipelines lack formal quality gates, silent corruption propagates from raw extraction directly into executive scorecards. Grounded in design science research and information quality theory, this study conducts a full-stack data engineering audit across 16,564 raw program-semester records scraped from 44 Indonesian public university registry portals alongside a deployed dimensional warehouse and Google Looker Studio front end. Field-level profiling uncovers a binary single-site scraper calibration fallacy: 43 of 44 institutions exhibit 100% header corruption across three institutional metadata columns (98.79% of all rows), while only the single calibration site parses cleanly. Composite-key auditing isolates 652 colliding keys generating 672 excess rows across six administrative restructuring patterns, and chi-square testing formally rejects random missingness across administrative status and degree levels. Warehouse inspection identifies an orphan foreign key and broken chronological sorting (Kendall rank correlation 0.4000). Downstream, benchmarking all six homonymous undergraduate-postgraduate program pairs in Looker Studio reveals 47.76% mean ratio inflation over weighted baselines and triggers false-positive statutory compliance alerts on 33.3% of compliant pairs. An eight-rule automated assertion suite and governed semantic contract restore zero-defect parity.

**Keywords:** Data governance; Dimensional modeling; Extract-transform-load; Missing data mechanisms; Self-service analytics

---

## 1. Introduction

Data quality determines whether business intelligence (BI) investments generate organizational value or institutionalize flawed executive decisions (Pipino et al., 2002; Strong et al., 1997; Wang & Strong, 1996). Across enterprise information systems, practitioners often treat data quality as an isolated preprocessing chore executed prior to dashboard design. Empirical warehousing studies show the opposite: upstream extraction defects, relational grain mismatches, and downstream presentation semantics compound multiplicatively across the BI stack (Vassiliadis, 2009; Wixom & Watson, 2001).

This architectural fragility is acute in open government data (OGD) ecosystems. Although public ministries increasingly publish administrative transparency portals, empirical OGD reviews demonstrate that public datasets frequently lack machine-readable application programming interfaces (APIs), consistent schema contracts, and durable entity identifiers (Attard et al., 2015; Zuiderwijk & Janssen, 2014). In Indonesian higher education, the National Higher Education Database (Pangkalan Data Pendidikan Tinggi, PDDikti) publishes official staffing and enrollment tables exclusively through dynamic client-side web pages. Prior studies of PDDikti have analyzed administrative data governance barriers qualitatively (Astuti et al., 2024) or evaluated reporting-client user acceptance (Bakri et al., 2023), leaving the physical engineering reliability of automated extraction and self-service BI consumption unexamined.

Parallel research on Self-Service Business Intelligence (SSBI) highlights a second vulnerability at the consumption boundary. While cloud visualization tools lower technical entry barriers for university analysts, Alpar and Schulz (2016), Lennerholt et al. (2018, 2021), and Passlick et al. (2023) caution that ungoverned self-service environments encourage broken joins, invalid default aggregations, and inconsistent key performance indicator (KPI) formulas. Yet field studies rarely measure the exact quantitative error rates produced when real-world non-API public-registry scrapes flow directly into dimensional CSV warehouses and cloud SSBI canvases.

Following Design Science Research (Hevner et al., 2004; Peffers et al., 2007) and established data quality assessment principles (Batini & Scannapieco, 2016; Cai & Zhu, 2015), this study executes a full-stack data engineering audit across an end-to-end public higher education BI pipeline spanning three physical layers: (1) a 44-institution raw Selenium scrape of Indonesia's Public Service Agency universities (`prodi_raw.csv`, 16,564 rows, 16 columns), (2) a deployed Kimball Star Schema warehouse (`Dim_Universitas`, `Dim_Prodi`, `Dim_Waktu`, and `Fact_Kapasitas_Pendidikan`), and (3) a live three-page Google Looker Studio dashboard connected to the warehouse extract (`master_looker_unsil.csv`, 201 rows, 41 program-degree pairs).

This investigation contributes four empirically grounded data engineering artifacts to information quality and BI systems research:

- **Proof of the Single-Site Scraper Calibration Fallacy.** Auditing all 16 raw scraped columns across 44 public institutions reveals a strict binary failure split: 43 of 44 institutions (97.73%) suffered 100.0% header corruption across `kode_pt`, `status_pt_univ`, and `akreditasi_pt_univ` (16,364 of 16,564 rows, 98.79%), whereas only the single site used for selector calibration (Universitas Siliwangi, 200 rows) parsed cleanly. Numeric body tables meanwhile passed 100% arithmetic verification (maximum error 0.0050).
- **Six-Pattern Composite-Key Collision Taxonomy and Non-MCAR Missingness Proof.** Key profiling isolates 652 unique colliding `(institution, kode_prodi, period)` keys producing 672 excess rows across six administrative restructuring patterns, led by `Aktif + Alih Bentuk` (78.07%). Applying Rubin's missing-data framework (Rubin, 1976), Pearson chi-square tests decisively reject Missing Completely at Random (MCAR) across administrative status ($\chi^2 = 9{,}463.43$, $p < 10^{-300}$, Cramér's $V = 0.7717$) and active degree levels ($\chi^2 = 561.21$, $p = 4.84 \times 10^{-119}$, Cramér's $V = 0.2076$).
- **Physical Star Schema Integrity Audit and Eight-Rule Automated Assertion Suite.** Inspecting deployed Star Schema tables exposes one orphan foreign key (`kode_prodi = 74202`) and alphabetical time-dimension distortion quantified by Kendall's rank correlation ($\tau = 0.4000$). We codify an eight-rule deterministic ETL assertion contract that catches 100% of schema, grain, and chronological defects before warehouse load.
- **Homonymous SSBI Distortion Benchmark and False-Positive Compliance Proof.** Benchmarking all six homonymous undergraduate-postgraduate (`S1`/`S2`) program pairs in Looker Studio proves that grouping by program name without degree level inflates ratios by +22.44% over true S1 values (up to +37.74%) and +47.76% over pooled weighted baselines (up to +60.5%), reaches 4.8× to 7.7× inflation in multi-term tables, and triggers **false-positive statutory compliance breaches on 33.3% (2 of 6) of legally compliant program pairs**.

The paper proceeds as follows. Section 2 synthesizes information quality theory, ETL reliability, open government data fragility, and SSBI governance challenges. Section 3 details our audited pipeline artifacts, statistical diagnostics, and assertion architecture. Section 4 reports empirical findings across extraction, missingness, dimensional storage, and SSBI rendering. Section 5 derives reusable design principles and scope boundaries. Section 6 concludes.

---

## 2. Theoretical Background and Related Work

### 2.1 Information Quality Dimensions and Missing-Data Mechanisms

Foundational information quality scholarship establishes that data fitness cannot be reduced to syntactic completeness alone. Wang and Strong (1996) organized data quality into four categories: intrinsic (accuracy and objectivity), contextual (relevancy and completeness), representational (interpretability and consistency), and accessibility. Strong et al. (1997) demonstrated that intrinsic defects introduced during operational capture rapidly escalate into contextual decision failures downstream. Operationalizing these concepts, Pipino et al. (2002) combined objective ratio metrics with subjective fitness checks, while Batini and Scannapieco (2016) and Cai and Zhu (2015) formalized multi-dimensional assessment protocols spanning completeness, consistency, schema conformity, and uniqueness across large heterogeneous repositories. Similarly, Ardagna et al. (2018) and Zaveri et al. (2015) emphasized context-aware automated quality profiling for web-sourced and linked open datasets.

When public registries exhibit widespread missing fields, analysts must determine whether gaps occur randomly or reflect systematic administrative processes. Rubin (1976) distinguished Missing Completely at Random (MCAR) from Missing at Random (MAR) and Missing Not at Random (MNAR). Treating structurally missing government records as MCAR biases both institutional completeness audits and longitudinal averages. Formal contingency testing across operational status and organizational strata is therefore mandatory before filtering or imputing public registry facts.

### 2.2 Open Government Data Fragility and ETL Engineering

Public-sector analytics frequently depends on open government portals designed for human browsing rather than programmatic ingestion. Systematic reviews by Attard et al. (2015), Zuiderwijk and Janssen (2014), and Zainuddin and Akhir (2024) document persistent technical impediments across national OGD platforms, including inconsistent HTML layouts, incomplete metadata schemas, absence of REST APIs, and silent structural revisions. In Indonesia, Hafidz et al. (2023) quantified open-data portal quality deficits across local government repositories using the Open Data Portal Quality (ODPQ) framework, while Astuti et al. (2024) identified fragmented institutional ownership and weak metadata standardization across university PDDikti submissions and Bakri et al. (2023) linked reporting friction to usability weaknesses inside the PDDikti Feeder client.

Within BI architectures (Chaudhuri et al., 2011; Chen et al., 2012), the extract-transform-load (ETL) layer absorbs this upstream volatility. Vassiliadis (2009) noted that ETL engineering consumes the majority of data warehouse development effort because source anomalies such as natural-key reuse, duplicate extracts, and type drift directly threaten referential integrity. Because conventional ETL tooling prioritizes workflow orchestration over cross-source semantics, Bansal and Kagemann (2015) argued for semantic-aware ETL integration, while Homayouni (2018) showed that defects inside ETL execution corrupt target data warehouses irrespective of upstream or application quality, requiring dedicated automated ETL testing. Wixom and Watson (2001) and Popovič et al. (2012) confirmed empirically that data quality and technical infrastructure maturity directly govern BI system success and analytical trust (Elbashir et al., 2008; Trieu, 2017).

### 2.3 Dimensional Modeling Rules and Self-Service BI Governance

Dimensional data warehousing relies on strict grain definitions and additivity contracts (Kimball & Ross, 2013; Moss & Atre, 2003). Periodic-snapshot fact tables store semi-additive balance counts (such as enrolled students per term) that sum legitimately across faculties or programs within one period, but never across multiple periods. Ratio measures are strictly non-additive and must always be derived dynamically from base numerators and denominators ($\sum M / \sum D$).

Modern cloud BI tools simplify visual authoring for non-technical university staff, yet self-service freedom introduces severe semantic hazards. Alpar and Schulz (2016) framed self-service BI governance as a delicate balance between user autonomy and centralized metric control. Empirical investigations by Lennerholt et al. (2018, 2021) identified "making data easy to access and use correctly" and preventing miscalculated user-built reports as top implementation challenges across organizations. Passlick et al. (2023) further mapped architectural maturity requirements for governed SSBI platforms, underscoring the necessity of locked semantic layers. Recent higher education BI reviews (Correa-Peralta et al., 2025; Sequeira et al., 2024; Stojanov & Daniel, 2024) and usability studies (Sorour & Atkins, 2025) corroborate that administrative dashboards frequently falter on data integrity rather than visual layout. Practitioner accounts from campus analytics teams confirm that systematic back-end data validation is mandatory to maintain trustworthy university dashboards (Abdou et al., 2021). Still, empirical engineering audits quantifying exact corruption rates from Selenium DOM extraction through Star Schema foreign keys to Looker Studio false-positive compliance alerts remain absent in the literature.

---

## 3. Methodology: Full-Stack Audit Protocol and Remediation Design

### 3.1 Audited BI Stack and Artifact Inventory

Applying the Design Science Research evaluation cycle (Hevner et al., 2004; Peffers et al., 2007), we audited four concrete software and data artifacts generated during an operational higher education BI deployment:

1. **Raw Web Extraction Corpus (`prodi_raw.csv`):** Extracted via Python Selenium WebDriver (`scrape_pddikti.py`) from the public PDDikti web portal across 44 Indonesian Public Service Agency (PTN-BLU) institutions over five consecutive terms (2023/24 Odd through 2025/26 Odd), totaling 16,564 rows across 16 columns.
2. **ETL Transformation Script (`run_etl.py`):** A Python/Pandas staging script designed to sanitize PDDikti extracts and emit dimensional warehouse tables.
3. **Physical Kimball Star Schema CSVs (`Data/Star_Schema/`):** Four exported tables representing an institutional deployment at Universitas Siliwangi (UNSIL): `Dim_Universitas.csv` (1 row), `Dim_Prodi.csv` (40 rows), `Dim_Waktu.csv` (5 rows), and `Fact_Kapasitas_Pendidikan.csv` (201 rows).
4. **Deployed Self-Service BI Front End (`master_looker_unsil.csv` + Google Looker Studio):** A flattened analytical export (201 rows, 41 unique `(program, degree)` pairs, 175 valid ratio observations) powering a three-page Looker Studio dashboard (Executive Overview, Program Detail Matrix, and Longitudinal Monitoring).

### 3.2 Four-Stage Diagnostic Protocol

Each layer of the BI stack was audited quantitatively using reproducible Python verification scripts:

- **Stage 1 (Column-Level Syntactic and DOM-Drift Profiling):** Every column in `prodi_raw.csv` ($N = 16{,}564$) was tested for null values, dash placeholders (`"-"`), embedded newline tokens (`\n`), shifted header labels (`"Jenjang"` captured inside institution status), and pagination string leakage (`"1\ndari\n..."`). Institution-level drift proportions were computed across all 44 PTN-BLU sites to test whether scraping failure occurred randomly or systematically across campuses.
- **Stage 2 (Composite-Key Collision and Structural Missingness Modeling):** Duplicate primary keys on the expected periodic-snapshot grain `(nama_universitas, kode_prodi, tahun_pelaporan)` were isolated and grouped by exact co-occurring status combinations. After status-prioritized deduplication (`Aktif > Alih Bentuk > Pembinaan > Tutup`, yielding 15,892 unique keys), ratio missingness (`rasio_dosen_mahasiswa == "-"`) was cross-tabulated against administrative status and active degree level (`D3`, `D4`, `S1`, `S2`, `S3`, `Profesi`). Independence was tested via Pearson's $\chi^2$ test ($\alpha = 0.05$) with Cramér's $V$ effect size to formally evaluate the MCAR hypothesis (Rubin, 1976).
- **Stage 3 (Dimensional Referential and Chronological Integrity Testing):** Physical Star Schema tables were checked for exact primary-key uniqueness, orphan foreign keys ($\text{FK}_{\text{Fact}} \setminus \text{PK}_{\text{Dim}}$), and chronological alignment. To quantify temporal axis distortion in `Dim_Waktu`, we computed Kendall's rank correlation $\tau$ between assigned integer surrogate keys (`id_waktu`) and true chronological semester order (`2023/24 Odd = 1` through `2025/26 Odd = 5`).
- **Stage 4 (Self-Service BI Semantic-Layer Benchmarking):** Every KPI scorecard and program matrix value rendered on the deployed Looker Studio dashboard was reproduced algebraically from `master_looker_unsil.csv`. Specifically, for all six homonymous `S1`/`S2` study-program pairs sharing identical `nama_program_studi` strings (`Agribisnis`, `Agroteknologi`, `Manajemen`, `Pendidikan Geografi`, `Pendidikan Jasmani`, and `Pendidikan Matematika`), we quantified three exact error indicators: (i) percentage inflation of naive `SUM(nilai_rasio)` over the true `S1` ratio, (ii) percentage inflation over the true pooled weighted ratio $(M_{\text{S1}} + M_{\text{S2}})/(D_{\text{S1}} + D_{\text{S2}})$, and (iii) false-positive compliance rate relative to Indonesia's statutory 1:30 (STEM) and 1:45 (Social/Humanities) thresholds.

### 3.3 Automated Eight-Rule ETL Assertion Architecture

To shift public-registry BI pipelines from post-hoc manual debugging to automated fault prevention (Homayouni, 2018), we formalize an eight-rule deterministic quality gate (`Assert_1` through `Assert_8`) enforced programmatically prior to any warehouse commit or Looker Studio refresh. Every rule operates as a blocking unit assertion covering header schema conformity, composite-key uniqueness, status precedence, denominator positivity, two-decimal arithmetic parity ($|r^{\text{scraped}} - M/D| \le 0.01$), 100% foreign-key coverage, strict monotonic chronological key ordering ($\tau = 1.00$), and governed semantic-layer field validation.

---

## 4. Empirical Audit Results

### 4.1 Column-Level Corruption and the Single-Site Scraper Calibration Fallacy

Table 1 reports the complete column-level defect audit across all 16 columns of `prodi_raw.csv` ($N = 16{,}564$ rows across 44 PTN-BLU institutions), visualized alongside institutional key collisions in Figure 1.

**Table 1.** Field-Level Syntactic and DOM-Drift Quality Audit Across the Raw PDDikti Corpus ($N = 16{,}564$ Rows, 44 PTN-BLU Institutions).

| Column Name | Defect Count | Defect Share (%) | Observed Defect Mechanism | Pipeline Severity |
| :--- | :---: | :---: | :--- | :--- |
| `kode_pt` | 16,364 | **98.79%** | DOM header drift returning `"-"` placeholder | Critical (Dim_Univ broken) |
| `status_pt_univ` | 16,364 | **98.79%** | Shifted DOM label capturing `"Jenjang"` header text | Critical (Dim_Univ broken) |
| `akreditasi_pt_univ` | 16,364 | **98.79%** | Leaked pagination tokens containing embedded `\n` (`"1\ndari\n..."`) | Critical (Dim_Univ broken) |
| `rasio_dosen_mahasiswa` | 4,280 | **25.84%** | Unparseable `"-"` string for zero-denominator or inactive records | High (Blocks numeric cast) |
| `jumlah_dosen_penghitung_rasio` | 4,280 | **25.84%** | Zero denominator ($D = 0$) aligned 1:1 with `"-"` ratios | High (Division-by-zero risk) |
| `jumlah_mahasiswa` | 4,106 | **24.79%** | Zero student headcount ($M = 0$) across closed or pre-intake rows | Moderate (Inactive slots) |
| `akreditasi_prodi` | 3,762 | **22.71%** | Unaccredited or legacy `"-"` grade placeholder | Moderate (Metadata gap) |
| 9 remaining core table columns* | 0 | **0.00%** | Clean syntactic capture across all 16,564 rows | Pass |

*Note:* Clean columns (0.00% syntactic nulls/dashes) comprise `nama_universitas`, `tahun_pelaporan`, `kode_prodi`, `nama_program_studi`, `status_prodi`, `jenjang`, `dosen_tetap`, `dosen_tidak_tetap`, and `total_dosen`.

![Figure 1. Column-Level Defect Rates in the Raw PDDikti Scrape and Top Institutions Driving Composite-Key Collisions.](figures/p2_fig1_corruption_collision_taxonomy.png)  
**Figure 1.** Column-Level Defect Rates in the Raw PDDikti Scrape and Top Institutions Driving Composite-Key Collisions.

Cross-tabulating header drift by institution uncovered a striking binary pattern that we term the **Single-Site Scraper Calibration Fallacy**:
- **43 of 44 institutions (97.73%)** exhibited **100.0% corruption** across all three university header attributes (`kode_pt`, `status_pt_univ`, and `akreditasi_pt_univ`), totaling `16,364` rows.
- **0 institutions** showed partial drift.
- **Exactly 1 of 44 institutions (2.27%)**, Universitas Siliwangi (`200` rows, `1.21%` of corpus), achieved **0.0% header drift**.

Inspecting `scrape_pddikti.py` explains this binary split. The CSS/XPath selectors for university header cards were calibrated and validated exclusively against Universitas Siliwangi's portal page during development. When deployed unattended across the remaining 43 campuses, minor header layout variations caused silent fallback captures (`"-"`, `"Jenjang"`, and pagination fragments) while returning HTTP 200 status codes and extracting the main numeric program table accurately. Arithmetic validation across all 12,181 active post-ETL records confirmed 100.0% formula fidelity between PDDikti's published ratio string and $M / D$ (maximum discrepancy `0.0050`, median `0.0023`). Silent partial extraction failure is therefore far more hazardous than script crashes because pipelines appear healthy while injecting corrupted dimension keys.

### 4.2 Six-Pattern Composite-Key Collision Taxonomy and Non-MCAR Missingness Proof

Key uniqueness testing on the atomic periodic-snapshot grain `(nama_universitas, kode_prodi, tahun_pelaporan)` identified **100 byte-identical duplicate rows** from pagination retry loops and **652 unique colliding composite keys** generating **672 excess rows** (`4.06%` of the raw corpus). Table 2 classifies every collision pattern observed across the 44 campuses.

**Table 2.** Empirical Taxonomy of Composite-Key Collisions on `(Institution, Program Code, Semester)` Across 44 PTN-BLU Institutions.

| Collision Status Pattern | Unique Colliding Keys | Share of Collisions (%) | Root Operational Cause | Deterministic Resolution |
| :--- | :---: | :---: | :--- | :--- |
| `Aktif + Alih Bentuk` | 509 | **78.07%** | Program restructuring reusing statutory `kode_prodi` alongside new active record | Retain `Aktif` row via status precedence |
| `Aktif + Aktif` | 88 | **13.50%** | Headless pagination retry duplicating active rows | Deduplicate on identical key + valid ratio |
| `Aktif + Tutup` | 20 | **3.07%** | Legacy closed cohort sharing code with reopened active entity | Retain `Aktif` row via status precedence |
| `Aktif + Aktif + Alih Bentuk` | 20 | **3.07%** | Compounded restructuring plus pagination retry (triple collision) | Priority filter + exact dedup (drops 2 rows) |
| `Alih Bentuk + Tutup` | 10 | **1.53%** | Sequential administrative transitions without active replacement | Retain latest status (`Alih Bentuk`), flag inactive |
| `Tutup + Tutup` | 5 | **0.77%** | Duplicated historical closure rows | Collapse duplicate closure row |
| **Total Colliding Keys** | **652 (672 excess rows)** | **100.00%** | Primarily restructuring reuse + scraper retries | **15,892 unique composite keys restored** |

Collisions concentrated heavily in multi-merger regional universities, led by Universitas Lambung Mangkurat (140 colliding keys), Universitas Jenderal Soedirman (130), Universitas Mulawarman (70), Universitas Sultan Ageng Tirtayasa (65), and Universitas Negeri Gorontalo (48) (Figure 1b). Without status-prioritized deduplication, standard SQL joins between fact and dimension tables trigger Cartesian row multiplication and inflate institutional enrollment totals.

Applying Rubin's missing-data framework (Rubin, 1976) to the 15,892 deduplicated unique keys formally refutes random missingness (Figure 2 and Table 3). Across administrative statuses, ratio missingness (`"-"`) is **100.0%** in `Tutup` (`1,813/1,813`), `Alih Bentuk` (`584/584`), and `Pembinaan` (`39/39`), compared with **9.43%** (`1,269/13,456`) among `Aktif` rows ($\chi^2 = 9{,}463.43$, $df = 3$, $p < 10^{-300}$, Cramér's $V = 0.7717$). Even after isolating strictly `Aktif` records across the six principal academic degree levels ($n = 13{,}024$), missingness remains strongly non-random ($\chi^2 = 561.21$, $df = 5$, $p = 4.84 \times 10^{-119}$, Cramér's $V = 0.2076$). Active `Profesi` programs exhibit **33.04%** missing ratios (`149/451`) and doctoral `S3` programs show **19.11%** (`129/675`), whereas undergraduate `S1` programs show only **5.23%** (`351/6,709`). Public registry missingness is thus structurally driven by program lifecycle transitions and specialized graduate/professional reporting cycles rather than random capture noise.

**Table 3.** Pearson Chi-Square Independence Audit of Ratio Missingness (`"-"`) Across Administrative Status and Active Degree Levels ($N = 15{,}892$ Deduplicated Keys).

| Stratification Dimension | Category | Total Keys | Missing Ratio (`"-"`) | Valid Ratio | Missing Rate (%) | Chi-Square Statistic & Effect Size |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **Administrative Status** | `Aktif` | 13,456 | 1,269 | 12,187 | 9.43% | $\chi^2 = 9{,}463.43$, $df = 3$, |
| *(All 15,892 keys)* | `Alih Bentuk` | 584 | 584 | 0 | 100.00% | $p < 10^{-300}$, |
| | `Pembinaan` | 39 | 39 | 0 | 100.00% | **Cramér's $V = 0.7717$** |
| | `Tutup` | 1,813 | 1,813 | 0 | 100.00% | *(MCAR rejected)* |
| **Active Degree Level** | `S1` (Bachelor) | 6,709 | 351 | 6,358 | 5.23% | $\chi^2 = 561.21$, $df = 5$, |
| *(`Aktif` records across* | `D3` (Diploma 3) | 1,241 | 81 | 1,160 | 6.53% | $p = 4.84 \times 10^{-119}$, |
| *6 primary degrees,* | `D4` (Applied Bachelor) | 1,390 | 125 | 1,265 | 8.99% | **Cramér's $V = 0.2076$** |
| *$n = 13{,}024$)* | `S2` (Master) | 2,558 | 245 | 2,313 | 9.58% | *(MCAR rejected)* |
| | `S3` (Doctorate) | 675 | 129 | 546 | 19.11% | |
| | `Profesi` (Professional) | 451 | 149 | 302 | **33.04%** | |

![Figure 2. Chi-Square Rejection of Random Missingness Across Administrative Status and Active Academic Degree Levels.](figures/p2_fig2_missingness_chi2_matrix.png)  
**Figure 2.** Chi-Square Rejection of Random Missingness Across Administrative Status and Active Academic Degree Levels.

### 4.3 Physical Star Schema Integrity Audit and Eight-Rule ETL Assertion Suite

Auditing the physical prototype Star Schema exported by `run_etl.py` (`Data/Star_Schema/`) exposed two structural defects that silently corrupt analytical joins and trend visualization:

1. **Orphan Foreign Key Defect:** `Fact_Kapasitas_Pendidikan.csv` (`201` rows) references **41 distinct program foreign keys**, whereas `Dim_Prodi.csv` holds only **40 primary keys**. Newly established program `kode_prodi = 74202` (`Hukum Bisnis S1`, 1 fact row) exists in the fact table without a matching dimension record, causing silent row loss under inner joins or ungrouped `NULL` faculty buckets under left joins.
2. **Alphabetical Surrogate Key Inversion in `Dim_Waktu.csv`:** Assigning `id_waktu` sequentially after sorting string labels (`Ganjil 2023 = 1`, `Ganjil 2024 = 2`, `Ganjil 2025 = 3`, `Genap 2023 = 4`, `Genap 2024 = 5`) inverted true chronological sequence (`1, 3, 5, 2, 4`). Evaluating ordinal agreement yields a severely degraded **Kendall's rank correlation $\tau = 0.4000$** ($p = 0.4833$), demonstrating why prototype longitudinal charts plotted `Genap 2023` after `Ganjil 2025`.

Table 4 defines the **Eight-Rule Automated ETL Assertion Suite** engineered to prevent every extraction, collision, warehouse, and semantic defect observed across Stages 1 to 4. Executing this assertion suite against the remediated pipeline achieves an **8/8 (100%) pass rate**, restoring `Dim_Waktu` rank correlation to $\tau = 1.0000$ via `YYYY{1|2}` integer keys (`20231..20251`) and achieving `0` orphan foreign keys (`41/41` coverage).

**Table 4.** Eight-Rule Automated ETL and Semantic-Layer Assertion Suite (`Assert_1` to `Assert_8`).

| Rule ID | Pipeline Stage | Formal Assertion Condition | Prototype Status | Remediated Status |
| :--- | :--- | :--- | :---: | :---: |
| `Assert_1` | Raw Ingestion | Header drift check: `pct(kode_pt == "-" or status == "Jenjang") == 0` | **FAIL (98.79%)** | **PASS (0.00%)** |
| `Assert_2` | Deduplication | Composite uniqueness: `COUNT(*) == COUNT_DISTINCT(id_univ, kode_prodi, period)` | **FAIL (672 excess)** | **PASS (0 excess)** |
| `Assert_3` | Status Gate | Active denominator rule: `ALL(status == "Aktif" AND D > 0)` in active fact view | **FAIL (4,280 null)** | **PASS (12,181 valid)** |
| `Assert_4` | Formula Parity | Arithmetic check: `MAX(|r_scraped - M/D|) <= 0.01` | PASS (0.0050) | **PASS (0.0050)** |
| `Assert_5` | Referential Integrity | Foreign key completeness: `Fact.FK_prodi SUBSET_OF Dim_Prodi.PK_prodi` | **FAIL (1 orphan: 74202)** | **PASS (41/41 keys)** |
| `Assert_6` | Temporal Monotonicity | Surrogate order check: `Kendall_tau(id_waktu_sort, chronological_rank) == 1.0` | **FAIL ($\tau = 0.4000$)** | **PASS ($\tau = 1.0000$)** |
| `Assert_7` | Entity Grain Key | Homonymous isolation: `COUNT_DISTINCT(Prodi_Jenjang) == COUNT_DISTINCT(kode_prodi, jenjang)` | **FAIL (35 vs. 41)** | **PASS (41 vs. 41)** |
| `Assert_8` | Semantic Additivity | Non-additive KPI check: `Weighted_Ratio == SUM(M)/SUM(D)` within single default term | **FAIL (4,235.66 vs. 26.70)** | **PASS (0.00 error)** |

### 4.4 Self-Service BI Benchmark: Homonymous Collapse and False-Positive Alerts

Auditing the live Google Looker Studio prototype built atop `master_looker_unsil.csv` confirmed that connecting clean flat warehouse exports directly to cloud SSBI canvases without a locked semantic layer triggers five compounding miscalculations. First, leaving Page 1 unfiltered summed semi-additive student counts across five semesters (`101,401` vs. true latest-term headcount `20,480`, a **395.1% inflation**) and summed non-additive ratios across 175 valid rows (`4,235.66` vs. true weighted ratio `26.70`, a **15,763.9% inflation**). Second, binding Page 1's lecturer card to general HR headcount (`total_dosen`, five-term sum `2,461`) rather than statutory ratio-eligible lecturers (`jumlah_dosen_penghitung_rasio`, five-term sum `3,755`; latest term `767`) obscured the legal denominator.

Most critically for operational decision making, Table 5 and Figure 3 benchmark all **six homonymous `S1`/`S2` study-program pairs** at UNSIL when Looker Studio groups tables by `nama_program_studi` without `jenjang` (collapsing 41 real programs into 35 rows).

**Table 5.** Quantitative Distortion Benchmark Across All Six Homonymous `S1`/`S2` Program Pairs in Ungoverned Google Looker Studio (2025/26 Odd and Five-Semester Rollups).

| Homonymous Program Name | True `S1` Ratio (Limit) | True `S2` Ratio | True Pooled Weighted Ratio | Ungoverned Looker Sum (`S1 + S2`) | Inflation vs. True `S1` (%) | Inflation vs. Pooled (%) | Page 3 5-Term Looker Sum (Multiplier) | Compliance Status Impact (vs. Statutory Limit) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| Manajemen | 47.89 (1:45) | 16.75 | 40.27 | **64.64** | +34.98% | +60.52% | 317.32 (6.6×) | True overload exaggerated by +16.75 pts |
| **Pendidikan Geografi** | **41.27 (1:45)** | 5.14 | 29.77 | **46.41** | +12.45% | +55.90% | 221.80 (5.4×) | **FALSE POSITIVE** (Compliant $\le 45 \to$ Breached $>45$) |
| **Pendidikan Jasmani** | **40.32 (1:45)** | 5.71 | 34.82 | **46.03** | +14.16% | +32.19% | 192.20 (4.8×) | **FALSE POSITIVE** (Compliant $\le 45 \to$ Breached $>45$) |
| Pendidikan Matematika | 23.60 (1:30) | 4.89 | 19.28 | **28.49** | +20.72% | +47.77% | 155.20 (6.6×) | Pushes compliant STEM near 1:30 warning zone |
| Agribisnis | 12.77 (1:30) | 4.82 | 11.58 | **17.59** | **+37.74%** | +51.90% | 98.90 (7.7×) | Distorts agricultural capacity benchmarking |
| Agroteknologi | 14.32 (1:30) | 2.09 | 11.87 | **16.41** | +14.60% | +38.25% | 86.70 (6.1×) | Distorts agricultural capacity benchmarking |
| **Mean Across 6 Pairs** | N/A | N/A | N/A | N/A | **+22.44%** | **+47.76%** | **6.2× mean** | **33.3% (2/6) False-Positive Statutory Alerts** |

![Figure 3. Quantitative Self-Service BI Ratio Distortion Across All Six Homonymous Undergraduate-Postgraduate Program Pairs.](figures/p2_fig3_ssbi_homonymous_distortion.png)  
**Figure 3.** Quantitative Self-Service BI Ratio Distortion Across All Six Homonymous Undergraduate-Postgraduate Program Pairs.

Table 5 delivers direct quantitative proof of the governance hazard predicted by Alpar and Schulz (2016) and Lennerholt et al. (2021). Across the six homonymous pairs, naive S1+S2 summation inflates reported 2025/26 Odd ratios by an average of **+22.44% over true S1 values** (maximum **+37.74%** in `Agribisnis`) and **+47.76% over true pooled weighted ratios** (maximum **+60.52%** in `Manajemen`). In Looker Studio Page 3's unfiltered five-semester summary table, distortion compounds to **4.8× to 7.7×** the true active ratio (`Manajemen = 317.32` vs. `47.89`). Most damagingly, two completely compliant undergraduate programs, `Pendidikan Geografi` (`41.27` vs. `1:45` cap) and `Pendidikan Jasmani` (`40.32` vs. `1:45` cap), cross the 1:45 statutory limit once their Master's ratios (`5.14` and `5.71`) are naively added (`46.41` and `46.03`). Ungoverned SSBI thus generates a **33.3% false-positive alert rate** among homonymous units, risking misdirected faculty hiring budgets. Enforcing `Assert_7` (`Prodi_Jenjang = CONCAT(nama_program_studi, " (", jenjang, ")")`) and `Assert_8` (`SUM(jumlah_mahasiswa) / SUM(jumlah_dosen_penghitung_rasio)` under a locked default period filter) lowers every semantic discrepancy to exactly `0.00`.

---

## 5. Discussion: Design Principles and Scope Boundaries

### 5.1 Four Reusable Design Principles for Non-API Public Sector BI

Translating our empirical audit into actionable Design Science guidance (Hevner et al., 2004; Vassiliadis, 2009), organizations constructing BI stacks atop non-API open government portals should institutionalize four engineering principles:

1. **Multi-Site Canary Validation Against Calibration Fallacy.** Never certify a headless scraper on a single anchor portal. Because 43 of 44 Indonesian PTN-BLU sites failed header extraction while returning HTTP 200 and clean numeric tables, ingestion pipelines must execute canary schema assertions across a stratified multi-institution sample before full-scale execution, decoupling master entity profiles from transactional table rows.
2. **Lifecycle-Aware Composite Keys and Structural Missingness Logging.** Public administrative entities undergo frequent legal mergers (`Alih Bentuk`), reusing statutory codes across simultaneous active and inactive records (78.07% of observed collisions). Warehouses must pair natural keys with administrative status precedence and preserve missingness metadata explicitly rather than applying blind MCAR row deletion, given our chi-square proof that missingness correlates heavily with status ($V = 0.7717$) and degree level ($V = 0.2076$).
3. **Blocking Pre-Load Dimensional Contract Assertions.** Embedding lightweight automated assertions (`Assert_1` through `Assert_8`) directly inside ETL orchestration intercepts orphan foreign keys (`74202`) and broken chronological surrogate mappings ($\tau = 0.4000$) before corrupted extracts reach downstream analytics consumers.
4. **Locked Semantic Layers in Cloud Self-Service BI.** Confirming Passlick et al. (2023) and Lennerholt et al. (2021), visual flexibility must never override mathematical additivity or entity grain. Cloud BI connectors must prohibit direct `SUM()` aggregation on precomputed ratio columns, enforce composite `(entity, degree)` display keys to prevent false-positive homonymous alerts, and lock single-period default filters on periodic-snapshot dashboards.

### 5.2 Scope Boundaries and Future Engineering Work

Three concrete boundaries frame this engineering study. First, our field-level web-scraping audit covers 44 Indonesian PTN-BLU public universities across five academic terms; replicating the Single-Site Calibration Fallacy test on non-API registries in public healthcare, municipal procurement, or private university clusters will establish broader cross-sector drift benchmarks. Second, our SSBI semantic audit focused on Google Looker Studio connected to flat CSV extracts; comparing default aggregation guardrails across Power BI (DAX semantic models), Tableau (LOD expressions), and Apache Superset will clarify which enterprise BI semantic layers best resist homonymous collapse and non-additive misuse. Third, integrating our eight-rule assertion suite into continuous integration workflows (such as Great Expectations or dbt tests) with automated Slack/email drift alerts represents a natural production hardening step for national education ministries.

---

## 6. Conclusion

Data quality failures inside non-API public BI pipelines rarely announce themselves through software crashes; instead, they propagate silently from brittle DOM selectors through dimensional foreign keys into misleading executive scorecards. Through a full-stack empirical audit of 16,564 raw PDDikti records across 44 Indonesian PTN-BLU institutions, a deployed Kimball Star Schema, and a live Google Looker Studio dashboard, this study quantified four interlocking vulnerabilities.

First, single-site scraper calibration triggered 100% institutional header corruption across 43 of 44 campuses (98.79% of rows) while preserving 100% numeric table fidelity. Second, administrative program restructuring (`Alih Bentuk`) generated 78.07% of 652 composite-key collisions, while chi-square testing decisively rejected random missingness across operational status ($\chi^2 = 9{,}463.43$, $V = 0.7717$) and active degree level ($\chi^2 = 561.21$, $V = 0.2076$). Third, physical Star Schema inspection revealed an orphan foreign key (`74202`) and chronological surrogate distortion ($\tau = 0.4000$). Fourth, ungoverned Looker Studio rollups inflated homonymous undergraduate-postgraduate ratios by +47.76% over pooled weighted baselines, reached 4.8× to 7.7× inflation in multi-term tables, and triggered 33.3% false-positive statutory compliance breaches on legally compliant programs. Enforcing our eight-rule automated assertion suite and governed semantic contract eliminates every identified failure mode, offering a reproducible engineering blueprint for trustworthy public-sector business intelligence.

---

## Declarations

**Funding:** This research received no specific grant from funding agencies in the public, commercial, or not-for-profit sectors.

**Competing Interests:** The authors declare no competing financial or non-financial interests.

**Declaration of AI-Assisted Technologies:** Generative AI editing assistants were used exclusively for English language refinement, APA 7th citation verification, and automated readability auditing. All code execution, statistical tests, and empirical audits were performed directly by the authors.

**Data and Code Availability:** Verification scripts, anonymized audit outputs, and the eight-rule ETL assertion suite are available upon reasonable request during peer review and will be archived publicly upon acceptance.

---

## References

Abdou, N., Karimi, A., Murarka, R., & Swarat, S. (2021). Rigorous data validation for accurate dashboards: Experience from a higher education institution. *IT Professional*, 23(3), 95–101. https://doi.org/10.1109/MITP.2021.3073799

Alpar, P., & Schulz, M. (2016). Self-service business intelligence. *Business & Information Systems Engineering*, 58(2), 151–155. https://doi.org/10.1007/s12599-016-0424-6

Ardagna, D., Cappiello, C., Samá, W., & Vitali, M. (2018). Context-aware data quality assessment for big data. *Future Generation Computer Systems*, 89, 548–562. https://doi.org/10.1016/j.future.2018.07.014

Astuti, H. M., Wibowo, R. P., & Herdiyanti, A. (2024). Towards the national higher education database in Indonesia: Challenges to data governance implementation from the perspective of a public university. *Procedia Computer Science*, 234, 1322–1331. https://doi.org/10.1016/j.procs.2024.03.130

Attard, J., Orlandi, F., Scerri, S., & Auer, S. (2015). A systematic review of open government data initiatives. *Government Information Quarterly*, 32(4), 399–418. https://doi.org/10.1016/j.giq.2015.07.006

Bakri, A. A., Vanchapo, A. R., Assery, S., Usulu, E. M., & Juli, L. (2023). The evaluation of PDDIKTI user acceptance using the unified theory of acceptance and use of technology approach. *Jurnal Informasi dan Teknologi*, 5(3), 31–35. https://doi.org/10.60083/jidt.v5i3.389

Bansal, S. K., & Kagemann, S. (2015). Integrating big data: A semantic extract-transform-load framework. *Computer*, 48(3), 42–50. https://doi.org/10.1109/MC.2015.76

Batini, C., & Scannapieco, M. (2016). Methodologies for information quality assessment and improvement. In *Data and Information Quality* (pp. 353–402). Springer. https://doi.org/10.1007/978-3-319-24106-7_12

Cai, L., & Zhu, Y. (2015). The challenges of data quality and data quality assessment in the big data era. *Data Science Journal*, 14, Article 2. https://doi.org/10.5334/dsj-2015-002

Chaudhuri, S., Dayal, U., & Narasayya, V. R. (2011). An overview of business intelligence technology. *Communications of the ACM*, 54(8), 88–98. https://doi.org/10.1145/1978542.1978562

Chen, H., Chiang, R. H., & Storey, V. C. (2012). Business intelligence and analytics: From big data to big impact. *MIS Quarterly*, 36(4), 1165–1188. https://doi.org/10.2307/41703503

Correa-Peralta, M., Vinueza-Martínez, J., & Castillo-Heredia, L. (2025). Evolution, topics and relevant research methodologies in business intelligence and data analysis in the academic management of higher education institutions: A literature review. *Results in Engineering*, 25, 103782. https://doi.org/10.1016/j.rineng.2024.103782

Elbashir, M. Z., Collier, P. A., & Davern, M. J. (2008). Measuring the effects of business intelligence systems: The relationship between business process and organizational performance. *International Journal of Accounting Information Systems*, 9(3), 135–153. https://doi.org/10.1016/j.accinf.2008.03.001

Hafidz, I., Adzanni, G. A., & Rakhmawati, N. A. (2023). Open data portal quality (ODPQ) framework based metric for assessing the quality of open data portals in Indonesian local governments. In *2023 International Conference on Smart-Green Technology in Electrical and Information Systems (ICSGTEIS)* (pp. 127–132). IEEE. https://doi.org/10.1109/ICSGTEIS60500.2023.10424389

Hevner, A. R., March, S. T., Park, J., & Ram, S. (2004). Design science in information systems research. *MIS Quarterly*, 28(1), 75–105. https://doi.org/10.2307/25148625

Homayouni, H. (2018). Testing extract-transform-load process in data warehouse systems. In *2018 IEEE International Symposium on Software Reliability Engineering Workshops (ISSREW)* (pp. 158–161). IEEE. https://doi.org/10.1109/ISSREW.2018.000-6

Kimball, R., & Ross, M. (2013). *The data warehouse toolkit: The definitive guide to dimensional modeling* (3rd ed.). Wiley.

Lennerholt, C., van Laere, J., & Söderström, E. (2018). Implementation challenges of self service business intelligence: A literature review. In *Proceedings of the 51st Hawaii International Conference on System Sciences (HICSS)* (pp. 5055–5063). https://doi.org/10.24251/hicss.2018.631

Lennerholt, C., Van Laere, J., & Söderström, E. (2021). User-related challenges of self-service business intelligence. *Information Systems Management*, 38(4), 309–323. https://doi.org/10.1080/10580530.2020.1814458

Moss, L. T., & Atre, S. (2003). *Business intelligence roadmap: The complete project lifecycle for decision-support applications*. Addison-Wesley Professional.

Passlick, J., Grützner, L., Schulz, M., & Breitner, M. H. (2023). Self-service business intelligence and analytics application scenarios: A taxonomy for differentiation. *Information Systems and e-Business Management*, 21(1), 159–191. https://doi.org/10.1007/s10257-022-00574-3

Peffers, K., Tuunanen, T., Rothenberger, M. A., & Chatterjee, S. (2007). A design science research methodology for information systems research. *Journal of Management Information Systems*, 24(3), 45–77. https://doi.org/10.2753/MIS0742-1222240302

Pipino, L. L., Lee, Y. W., & Wang, R. Y. (2002). Data quality assessment. *Communications of the ACM*, 45(4), 211–218. https://doi.org/10.1145/505999.506010

Popovič, A., Hackney, R., Coelho, P. S., & Jaklič, J. (2012). Towards business intelligence systems success: Effects of maturity and culture on analytical decision making. *Decision Support Systems*, 54(1), 729–739. https://doi.org/10.1016/j.dss.2012.08.017

Rubin, D. B. (1976). Inference and missing data. *Biometrika*, 63(3), 581–592. https://doi.org/10.1093/biomet/63.3.581

Sequeira, R., Reis, A., Alves, P., & Branco, F. (2024). Roadmap for implementing business intelligence systems in higher education institutions: Systematic literature review. *Information*, 15(4), 208. https://doi.org/10.3390/info15040208

Sorour, A., & Atkins, A. (2025). Developing BI scorecards for assessing higher education quality dashboards using human-computer interaction concept: A case study. *Cloud Computing and Data Science*, 6(1), 35–53. https://doi.org/10.37256/ccds.6120255631

Stojanov, A., & Daniel, B. K. (2024). A decade of research into the application of big data and analytics in higher education: A systematic review of the literature. *Education and Information Technologies*, 29, 5807–5831. https://doi.org/10.1007/s10639-023-12033-8

Strong, D. M., Lee, Y. W., & Wang, R. Y. (1997). Data quality in context. *Communications of the ACM*, 40(5), 103–110. https://doi.org/10.1145/253769.253804

Trieu, V.-H. (2017). Getting value from business intelligence systems: A review and research agenda. *Decision Support Systems*, 93, 111–124. https://doi.org/10.1016/j.dss.2016.09.019

Vassiliadis, P. (2009). A survey of extract-transform-load technology. *International Journal of Data Warehousing and Mining*, 5(3), 1–27. https://doi.org/10.4018/jdwm.2009070101

Wang, R. Y., & Strong, D. M. (1996). Beyond accuracy: What data quality means to data consumers. *Journal of Management Information Systems*, 12(4), 5–33. https://doi.org/10.1080/07421222.1996.11518099

Wixom, B. H., & Watson, H. J. (2001). An empirical investigation of the factors affecting data warehousing success. *MIS Quarterly*, 25(1), 17–41. https://doi.org/10.2307/3250957

Zainuddin, Z., & Akhir, E. A. P. (2024). Systematic literature review of data quality in open government data: Trend, methods, and applications. *IEEE Access*, 12, 148466–148487. https://doi.org/10.1109/ACCESS.2024.3475577

Zaveri, A., Rula, A., Maurino, A., Pietrobon, R., Lehmann, J., & Auer, S. (2015). Quality assessment for linked data: A survey. *Semantic Web*, 7(1), 63–93. https://doi.org/10.3233/SW-150175

Zuiderwijk, A., & Janssen, M. (2014). Open data policies, their implementation and impact: A framework for comparison. *Government Information Quarterly*, 31(1), 17–29. https://doi.org/10.1016/j.giq.2013.04.003
