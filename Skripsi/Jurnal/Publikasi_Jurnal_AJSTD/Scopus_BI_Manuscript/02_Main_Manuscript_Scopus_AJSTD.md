# Uncovering the Macro-Micro Aggregation Masking Effect in Higher Education Capacity Governance: A Multi-Institutional Dimensional Business Intelligence and Dual-Threshold Prescriptive Framework

## Abstract
Public higher education registries publish staffing ratios as campus-wide aggregates, concealing localized instructional overloads across academic units. Prior educational business intelligence research prioritizes student dropout prediction or single-campus descriptive dashboards while overlooking multi-institutional aggregation distortion and statutory dual-threshold compliance. Grounded in design science research, this study constructs an end-to-end dimensional business intelligence framework uniting automated web extraction, deterministic extract-transform-load validation, a non-additive Kimball star schema, nonparametric disparity auditing, and budget-constrained prescriptive staffing optimization. Across 16,564 raw records scraped from Indonesia's national higher education registry covering 44 public service agency institutions over five semesters (2023 to 2025), the pipeline intercepts 98.79% metadata drift, 672 restructuring key collisions, and 4,280 unparseable ratios. This filtering yields 12,181 verified active observations across 42 institutions. Every institution reports a compliant macro ratio below 30 students per lecturer in the latest term (national weighted ratio 11.53). However, 57.14% hold programs exceeding 30, and 35.71% conceal confirmed dual-threshold statutory breaches requiring 263 targeted lecturer hires nationwide. Naive unweighted averaging induces up to 256.01% distortion. At the second-most-burdened university, dual-threshold auditing uncovers 75.0% more active violations than single-threshold screening and prescribes 21 targeted hires under transparent fiscal trade-offs.

**Keywords:** Data warehousing; Decision support systems; Ecological fallacy; Lecturer-student ratio; Self-service analytics

---

## 1. Introduction

University executives and ministries depend on lecturer-to-student ratios to safeguard instructional quality, justify faculty recruitment budgets, and maintain institutional accreditation. Across public higher education systems, national registries publish these indicators primarily as campus-level summaries or static web tables. When oversight relies on a single institutional average, small postgraduate or laboratory programs offset severely overcrowded undergraduate cohorts. Quantitative social science classifies this distortion as ecological fallacy (Robinson, 1950) and aggregation reversal (Simpson, 1951). Under macro-only reporting, a university appears fully compliant while individual study programs breach statutory limits semester after semester.

In Indonesia, this structural blind spot creates direct operational risk. The National Higher Education Database (Pangkalan Data Pendidikan Tinggi, PDDikti) operates as the official national registry for higher education institutions. Prior empirical studies document fragmented data governance, inconsistent reporting semantics, and user friction across public universities interacting with PDDikti (Astuti et al., 2024; Bakri et al., 2023). Indonesian statutory regulations explicitly split permissible lecturer-to-student limits by disciplinary cluster. Programs in science, technology, engineering, mathematics, agriculture, architecture, and health sciences (STEM) face a 1:30 cap, whereas social sciences, humanities, economics, law, and education carry a 1:45 cap (Ministry of Research, Technology, and Higher Education of the Republic of Indonesia, 2016, 2018). These ceilings sit within Indonesia's national standards and quality assurance statutes (Ministry of Education and Culture of the Republic of Indonesia, 2020; Ministry of Education, Culture, Research, and Technology of the Republic of Indonesia, 2023). Yet PDDikti offers neither a public analytical application programming interface (API) nor automated dual-threshold compliance tracking. Academic planners therefore fall back on manual spreadsheet checks or uniform threshold shortcuts.

Research on business intelligence (BI) in higher education has expanded quickly, but systematic reviews expose a clear topical skew (Correa-Peralta et al., 2025; Sequeira et al., 2024; Stojanov & Daniel, 2024). Most studies target student learning analytics, dropout prediction, and individual performance clustering (Ismaili & Besimi, 2024; Yunita et al., 2022). Administrative capacity governance and multi-institutional data warehousing receive far less engineering scrutiny. Three specific gaps persist across the literature:

1. **Unquantified ETL vulnerability in non-API public registries.** Extract-transform-load (ETL) reliability governs downstream warehouse trust (Vassiliadis, 2009; Wixom & Watson, 2001). Even so, educational BI papers seldom audit raw schema drift, program restructuring key collisions, or missing denominators before dimensional loading.
2. **Unmeasured macro-micro masking and self-service semantic failure.** Dimensional modeling theory defines ratios as strictly non-additive facts that must be recomputed from base numerators and denominators (Kimball & Ross, 2013). Parallel research warns that ungoverned self-service BI tools invite erroneous aggregations (Alpar & Schulz, 2016). Despite these warnings, empirical studies have not quantified how severely aggregation masking and semantic errors distort public university capacity audits.
3. **Absence of dual-threshold prescriptive staffing engines.** Institutional BI implementations typically end at descriptive dashboards or interface scorecards (Guorui, 2023; Lv, 2025; Sorour & Atkins, 2025). Few architectures combine nonparametric disciplinary testing with budget-constrained hiring optimization grounded in statutory rules.

This study closes all three gaps through a Design Science Research (DSR) investigation (Hevner et al., 2004; Peffers et al., 2007) built on a two-tier empirical design. At the national tier, we extract and audit a five-semester panel (2023/24 Odd through 2025/26 Odd) spanning 44 Indonesian Public Service Agency universities and polytechnics (Perguruan Tinggi Negeri Badan Layanan Umum, PTN-BLU). At the institutional tier, we design, deploy, and audit a Kimball Star Schema and Google Looker Studio prototype for Universitas Siliwangi (UNSIL). Our national benchmark independently identifies UNSIL as carrying the second-highest weighted capacity burden among all 42 active PTN-BLU institutions, establishing it as a high-priority empirical case.

This paper makes four verified contributions to business intelligence engineering and higher education governance:

- **Deterministic ETL Quality Gate for Non-API Registries.** Across 16,564 raw PDDikti records from 44 PTN-BLU institutions, our pipeline isolates 98.79% document object model (DOM) header drift, 100 exact duplicates, 672 restructuring key collisions (`Alih Bentuk`), and 4,280 unparseable ratio entries (25.84%). Status-prioritized deduplication and arithmetic checking produce 12,181 active observations across 42 institutions with 100.0% ratio fidelity (maximum formula divergence 0.0050).
- **National Proof of Aggregation Masking, Non-Additive Error, and Statutory Blind Spots.** In 2025/26 Odd, 100.0% of benchmarked PTN-BLU institutions (42/42) report compliant macro weighted ratios below 30 (national weighted ratio 11.53; Gini inequality 0.5006). Yet 57.14% (24/42) contain programs exceeding 1:30, and conservative statutory classification confirms that 35.71% (15/42) mask verified dual-threshold violations (42 programs nationally; double the 21 caught by uniform 1:45 auditing). Excluding batch Teacher Professional Education (Pendidikan Profesi Guru, PPG) cohorts, achieving full national PTN-BLU compliance requires 263 targeted lecturer hires, 73.8% of which address STEM/Health overloads. Meanwhile, naive unweighted averaging creates a 9.66% median institutional error and spikes to 256.01% distortion at Universitas Malikussaleh.
- **Empirical Audit and Remediation of Five Self-Service BI Semantic Failure Modes.** Auditing a deployed three-page Google Looker Studio prototype against the underlying Star Schema exposes five reproducible errors: non-additive ratio summation, semi-additive snapshot double-counting, homonymous S1/S2 grain collapse, denominator mismatch, and lexicographical time sorting. Governed semantic formulas and composite keys resolve all five defects to zero numerical discrepancy.
- **Institutional Dual-Threshold Ablation, Violation Persistence Index (VPI), and Constrained Hiring Frontier.** At UNSIL (175 valid observations across 41 program-degree pairs), nonparametric tests confirm wide disciplinary disparity (Mann-Whitney $U = 5{,}692.5$, $p = 2.15 \times 10^{-8}$, rank-biserial $r = 0.491$) and longitudinal shifts (Friedman $\chi^2 = 16.03$, $p = 0.0030$). Dual-threshold logic uncovers 86.7% more five-semester violations (28 vs. 15) and 75.0% more active 2025/26 Odd breaches (7 vs. 4) than single-threshold auditing. Pairing VPI with closed-form minimum-hiring equations identifies two chronic 100% violating programs and maps an exact Pareto hiring trade-off across budgets of 5 to 21 lecturers.

The remainder of this article proceeds as follows. Section 2 reviews educational BI, dimensional warehousing, ecological fallacy, and Indonesian higher education data governance, situating our contributions in a comparative matrix. Section 3 details the DSR protocol, two-tier data provenance, ETL gates, Kimball Star Schema, mathematical models, and statistical methods. Section 4 reports national ETL audit findings, 42-institution masking proofs, UNSIL deep-dive and budget-constrained optimization results, and the Looker Studio semantic audit. Section 5 examines theoretical, engineering, and policy implications alongside explicit scope boundaries. Section 6 concludes the paper.

---

## 2. Literature Review and Research Positioning

### 2.1 Business Intelligence and Dimensional Warehousing in Higher Education

Business intelligence links data extraction, multidimensional storage, online analytical processing (OLAP), and visual reporting to support institutional decisions (Chaudhuri et al., 2011; Chen et al., 2012; Trieu, 2017). Two architectural paradigms anchor enterprise warehousing: the normalized enterprise repository formalized by Inmon (2005) and the process-centric dimensional star schema developed by Kimball and Ross (2013). Project execution commonly follows staged lifecycles such as the six-phase BI roadmap of Moss and Atre (2003). Within public universities facing tight engineering budgets, Kimball star schemas offer clear query paths, straightforward schema evolution, and direct compatibility with cloud BI platforms (Wixom & Watson, 2001).

Systematic literature reviews show that higher education analytics still underinvests in administrative BI. Stojanov and Daniel (2024) examined 75 studies indexed in Scopus, Web of Science, and IEEE Xplore over ten years. They found that higher education analytics focuses overwhelmingly on student learning trajectories, leaving administrative planning and staff workload governance comparatively neglected. Correa-Peralta et al. (2025) analyzed 755 Scopus publications from 2019 to 2023 and reported the same concentration around learning analytics, dropout modeling, and educational data mining. Earlier PRISMA synthesis by Santi and Putra (2018) similarly cataloged BI tools and techniques across universities without examining multi-campus aggregation error. Reviewing BI adoption roadmaps for universities, Sequeira et al. (2024) traced recurring implementation failures to unverified source data, conflicting KPI definitions, and weak links between dashboards and executive decisions.

Applied educational warehousing studies mirror this gap. Rodzi et al. (2015) demonstrated at Universiti Teknologi Malaysia how cross-table academic data integration and ETL workflows anchor institutional BI frameworks. Hamoud et al. (2021) built an independent educational data mart covering student grades across eight subjects in a single private school. Ismaili and Besimi (2024) designed a predictive data warehouse for early detection of at-risk students at one European university. Conceptual and descriptive works by Guorui (2023), Elugbaju et al. (2024), Chigbu and Makapela (2025), Lv (2025), and Xu (2025) discuss data-driven leadership, evaluation warehouses, and big-data visualization frameworks. None of these studies audits multi-institutional ETL defects from public registries or computes statutory hiring allocations. Likewise, Sorour and Atkins (2025) developed human-computer interaction scorecards to judge BI dashboard usability in Saudi Arabian universities, focusing on interface ergonomics rather than semantic aggregation validity.

### 2.2 Non-Additive Ratios, Ecological Fallacy, and Self-Service BI Governance

Reliable capacity reporting depends on strict mathematical additivity. Kimball and Ross (2013) group fact table measures into three distinct additivity classes. Additive facts sum cleanly across every dimension. Semi-additive facts, such as active student headcount snapshots, sum across organizational units but never across time periods. Non-additive facts, including ratios and percentages, cannot be summed or naively averaged across any hierarchy. Accurate aggregate staffing ratios require storing atomic student ($M$) and lecturer ($D$) totals at the lowest fact grain and recomputing $\sum M / \sum D$ dynamically on every rollup.

Violating these aggregation boundaries produces two classic statistical failures. Robinson (1950) demonstrated through ecological fallacy that group-level indicators cannot validly represent constituent subgroup behavior. Simpson (1951) further showed that subgroup disparities can reverse or vanish when heterogeneous strata are pooled. Inside public universities, combining small Master's and Doctoral cohorts with high-volume undergraduate programs pulls campus averages downward, hiding localized teaching bottlenecks. Compounding this issue, Alpar and Schulz (2016) warned that expanding self-service BI access without a governed semantic layer exposes organizations to miscalculated KPIs, collapsed entity keys, and flawed executive charts. Drawing on operational deployment at California State University, Fullerton, Abdou et al. (2021) likewise stressed that university dashboards require strict pre-release data validation before informing institutional decisions. Field audits quantifying these exact semantic failures on deployed higher education dashboards remain rare.

### 2.3 Indonesian Higher Education Data Governance and Statutory Ratio Limits

Indonesia operates one of the world's largest decentralized university networks, monitored centrally through PDDikti. Existing Indonesian information systems research examines PDDikti mainly through behavioral adoption or single-campus qualitative lenses. Bakri et al. (2023) applied the Unified Theory of Acceptance and Use of Technology (UTAUT) to the PDDikti Feeder client. Their survey confirmed that performance expectancy, social influence, and perceived credibility drive user adoption, whereas technical defects hinder reporting workflows. Astuti et al. (2024) analyzed PDDikti data governance at a public university and documented unclear data stewardship, inconsistent metadata rules, and reactive compliance submissions. Taking a multi-source big-data approach across 13 Indonesian provinces, Yunita et al. (2022) combined registry records with socioeconomic variables via principal component analysis and clustering to predict student academic risk rather than institutional staffing balance. More recently, Komarudin et al. (2023) designed a Key Performance Indicator (*Indikator Kinerja Utama*, IKU) dashboard for Indonesian higher education aligned with Presidential Regulation No. 39 of 2019 (One Data Indonesia), targeting standardized metric visualization rather than statutory ratio masking or constrained hiring budgets.

Indonesia's statutory staffing ceilings establish clear disciplinary governance criteria. Ministerial regulations on educator registration and university licensing mandate two statutory ratio ceilings (Ministry of Research, Technology, and Higher Education of the Republic of Indonesia, 2016, 2018). Natural sciences, engineering, computing, agriculture, architecture, and health sciences carry a maximum ratio of 1:30. Social sciences, humanities, law, economics, business, and education operate under a 1:45 ceiling. Broader national higher education standards and quality assurance frameworks require universities to sustain compliant educator ratios continuously across active programs (Ministry of Education and Culture of the Republic of Indonesia, 2020; Ministry of Education, Culture, Research, and Technology of the Republic of Indonesia, 2023). Public Service Agency institutions (PTN-BLU) occupy a sensitive middle governance tier. Unlike fully autonomous legal-entity universities (PTN-BH), PTN-BLU campuses exercise flexible financial management under direct ministerial oversight, making auditable, program-level hiring evidence vital for payroll approval and accreditation defense.

### 2.4 Comparative Research Positioning

Table 1 contrasts this study against eleven representative publications across educational BI, data warehousing, and Indonesian higher education analytics. The present framework is the first to combine a multi-institutional public-registry ETL audit, formal proof of macro-micro aggregation masking, empirical remediation of self-service BI semantic failures, statutory dual-threshold testing, and budget-constrained prescriptive staffing outputs.

**Table 1.** Comparative Positioning of Representative Higher Education BI and Data Governance Studies.

| Study | Geographic / Institutional Scope | Primary Analytical Domain | Multi-Inst. ETL Audit | Non-Additive / Masking Proof | Self-Service BI Semantic Audit | Dual-Threshold Compliance | Prescriptive Resource Output |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| Hamoud et al. (2021) | 1 private school (Iraq) | Student grade data mart & OLAP | No | No | No | No | No |
| Yunita et al. (2022) | Multi-province students (Indonesia) | Student achievement clustering | No | No | No | No | No |
| Bakri et al. (2023) | PDDikti Feeder users (Indonesia) | UTAUT user acceptance survey | No | No | No | No | No |
| Guorui (2023) | Conceptual / general colleges (China) | Educational DW practice overview | No | No | No | No | No |
| Astuti et al. (2024) | 1 public university (Indonesia) | PDDikti data governance barriers | No | No | No | No | No |
| Elugbaju et al. (2024) | Conceptual (International) | Data-driven governance model | No | No | No | No | No |
| Ismaili & Besimi (2024) | 1 university (North Macedonia) | Predictive at-risk student DW | No | No | No | No | No |
| Sequeira et al. (2024) | Systematic review (Global) | HEI BI implementation roadmap | No | No | No | No | No |
| Sorour & Atkins (2025) | Saudi Arabian HEIs | HCI usability BI scorecards | No | No | Partial (UI) | No | No |
| Lv (2025) | Conceptual / evaluation (China) | DW in educational evaluation | No | No | No | No | No |
| Xu (2025) | 1 university evaluation (China) | Big data visualization DSS | No | No | No | No | No |
| **Present Study** | **44 PTN-BLU national + UNSIL case (Indonesia)** | **Capacity governance BI & prescriptive DSS** | **Yes (16,564 rows)** | **Yes (42 inst.)** | **Yes (5 modes)** | **Yes (1:30 / 1:45)** | **Yes (+263 nat. / +21 UNSIL)** |

---

## 3. Methodology: Dimensional BI Architecture and Analytical Protocol

### 3.1 Research Paradigm and Four-Layer Architecture

This research follows the Design Science Research (DSR) paradigm (Hevner et al., 2004). We operationalize it through the six-activity DSR methodology of Peffers et al. (2007): problem identification, objective definition, artifact design, multi-tier demonstration, quantitative evaluation, and architectural communication. Artifact engineering integrates the six-stage BI Roadmap (Moss & Atre, 2003) with Kimball dimensional data modeling (Kimball & Ross, 2013).

Figure 1 outlines the four-layer BI architecture built in this study. Layer 1 automates data extraction from the non-API PDDikti web portal via Selenium headless browser orchestration. Layer 2 executes a Python/Pandas deterministic ETL and data quality gate. Layer 3 persists verified facts in a governed Kimball Star Schema enforcing non-additive ratio grain and foreign-key integrity. Layer 4 delivers dual-layer decision support combining interactive Google Looker Studio dashboards with nonparametric statistical testing and prescriptive staffing optimization.

![Figure 1. End-to-End Business Intelligence and Dimensional Data Warehouse Architecture for Higher Education Capacity Governance.](figures/fig1_bi_architecture.png)  
**Figure 1.** End-to-End Business Intelligence and Dimensional Data Warehouse Architecture for Higher Education Capacity Governance.

### 3.2 Two-Tier Data Corpus and Snapshot Provenance

Our empirical design spans five consecutive academic reporting terms: 2023/24 Odd (`Ganjil 2023`), 2023/24 Even (`Genap 2023`), 2024/25 Odd (`Ganjil 2024`), 2024/25 Even (`Genap 2024`), and 2025/26 Odd (`Ganjil 2025`).

- **Tier 1 (National PTN-BLU Benchmark):** Automated scraping captured 44 institutional profile tables (`univ_raw.csv`) and 16,564 raw program-semester records (`prodi_raw.csv`) from PDDikti. After deterministic quality gating (Section 3.3), the verified national panel retains 12,181 active observations across 42 PTN-BLU institutions (27 universities, 13 polytechnics, and 2 institutes) representing 2,683 unique institution-program entities. Two scraped institutions contained no valid active ratio entries during the five-semester window and exited at the active-ratio filter gate.
- **Tier 2 (UNSIL Institutional Warehouse and Deployment Case):** Tier 1 national benchmarking ranked Universitas Siliwangi (UNSIL) second highest in weighted burden across all 42 PTN-BLU institutions (25.19 weighted ratio, behind Universitas Cenderawasih at 25.83). UNSIL therefore offers a mathematically selected, high-priority testbed. To capture complete faculty attributes and current student registrations for operational deployment, we executed a refreshed UNSIL-specific PDDikti extraction (`unsil_prodi_fresh.csv`) and built the governed analytical table (`master_looker_unsil.csv`). This Tier 2 warehouse covers 201 program-semester rows across 41 distinct `(program, degree)` pairs in six faculties (`FEB`, `FIK`, `FISIP`, `FKIP`, `FT`, and `Faperta`). Of these rows, 175 contain valid active ratios and 26 represent newly opened, inactive, or zero-denominator semester slots.

Explicit snapshot provenance prevents cross-tier ambiguity. In 2025/26 Odd, the synchronized national batch (`prodi_raw.csv`) records 19,320 UNSIL students and 767 ratio-eligible lecturers across 37 active valid programs (weighted ratio 25.19; 3 programs above 1:45; 5 dual-threshold breaches). The later refreshed extraction (`unsil_prodi_fresh.csv`) captures finalized odd-semester course registration (`KRS`) updates across 36 of those 37 programs. Active headcount increased by 1,160 students (+6.0%) to 20,480 while ratio-eligible lecturers stayed constant at 767. This update raised UNSIL's weighted ratio to 26.70 (4 programs above 1:45; 7 dual-threshold breaches) and added one newly opened program (`Hukum Bisnis S1`, code `74202`) without ratio data yet. UNSIL's Tier 1 ratio (25.19, Rank #2) thus acts as a conservative lower bound relative to its finalized Tier 2 load (26.70). All cross-university benchmarks use the synchronized Tier 1 snapshot so every institution is evaluated at identical timing. All UNSIL faculty, longitudinal, and budget-optimization audits rely on the finalized Tier 2 warehouse.

### 3.3 Non-API Extraction and Six-Step Deterministic ETL Quality Gate

PDDikti renders program tables dynamically via client-side JavaScript without a public analytical REST API. Ingestion therefore ran Selenium WebDriver with headless Chrome (`scrape_pddikti.py`), incorporating explicit DOM waits, multi-page table traversal, retry backoff, and verbatim raw CSV staging. Because live public portals undergo unannounced layout shifts (Vassiliadis, 2009), our Python/Pandas ETL pipeline enforces six sequential validation gates before dimensional loading:

1. **DOM Header Drift Quarantine:** Scans institutional header columns (`kode_pt`, `status_pt_univ`, `akreditasi_prodi`) for selector misalignment, shifted field labels (such as `"Jenjang"` landing in institution status), and pagination strings (`"1\ndari\n..."`). Quarantined header fields are reconciled against verified `univ_raw.csv` profiles.
2. **Exact Duplicate Elimination:** Strips byte-identical rows created by browser pagination retries.
3. **Status-Prioritized Composite-Key Deduplication:** Resolves primary-key collisions on `(nama_universitas, kode_prodi, tahun_pelaporan)` caused when restructured programs (`Alih Bentuk`) share a statutory `kode_prodi` with the successor active record in the same semester. Records are ranked deterministically by status precedence (`Aktif > Alih Bentuk > Pembinaan > Tutup`) and valid ratio presence.
4. **Ratio Parsing and Denominator Filtering:** Parses colon-delimited PDDikti strings (`"1 : 37.86"`) into floats, isolates unparseable `"-"` tokens, and enforces $D > 0$.
5. **Arithmetic Formula Fidelity Check:** Recomputes $\hat{r}_{i,t} = M_{i,t} / D_{i,t}$ from scraped student ($M_{i,t}$) and ratio-eligible lecturer ($D_{i,t}$) totals, asserting $|r^{\text{scraped}}_{i,t} - \hat{r}_{i,t}| \le 0.01$ across every valid row.
6. **Batch-Outlier Stratification and Foreign-Key Gate:** Flags batch-intake Teacher Professional Education (`Pendidikan Profesi Guru`, PPG) rows (`is_ppg = True`) for transparent sensitivity reporting and asserts 100% foreign-key completeness across all dimension tables.

### 3.4 Governed Kimball Star Schema and Semantic Remediation Contract

The warehouse implements a Kimball Star Schema (Kimball & Ross, 2013) at the periodic-snapshot grain of **one study program entity per reporting semester**. Central fact table `Fact_Kapasitas_Pendidikan` links via explicit keys to three conformed dimensions:

- **`Dim_Universitas`:** Primary key `id_univ`, storing institution name, PTN-BLU legal class, institutional category (`University`, `Polytechnic`, `Institute`), city, and province.
- **`Dim_Prodi`:** Primary key `id_prodi` maps one-to-one onto composite entity `(id_univ, kode_prodi, jenjang)`. Its attributes store program name, degree level (`D3`, `D4`, `S1`, `S2`, `S3`, `Profesi`), composite key `prodi_jenjang`, status, accreditation, faculty, disciplinary cluster (`STEM` vs. `Social/Humanities`), PPG flag, and statutory ceiling $\tau_i \in \{30, 45\}$.
- **`Dim_Waktu`:** Integer chronological surrogate key `id_waktu_sort` (`20231` for 2023/24 Odd through `20251` for 2025/26 Odd), reporting label, semester parity (`Odd`/`Even`), and academic year.
- **`Fact_Kapasitas_Pendidikan`:** Composite grain `(id_univ, id_prodi, id_waktu_sort)` storing semi-additive snapshot counts (`jumlah_mahasiswa` $M_{i,t}$, `jumlah_dosen_penghitung_rasio` $D_{i,t}$, `dosen_tetap`, `dosen_tidak_tetap`, `total_dosen`), atomic ratio $r_{i,t}$, and binary compliance flags.

Iterative DSR auditing of our initial prototype ETL script (`run_etl.py`) and Google Looker Studio dashboard uncovered two upstream schema flaws and five downstream semantic failure modes. Upfront, the prototype assigned `id_waktu` alphabetically (`Ganjil 2023 = 1`, `Ganjil 2024 = 2`, `Ganjil 2025 = 3`, `Genap 2023 = 4`, `Genap 2024 = 5`), scrambling longitudinal lines; in addition, `Dim_Prodi` dropped one newly created foreign key (`74202`, `Hukum Bisnis S1`), leaving 40 dimension rows against 41 fact entities. Enforcing integer chronological keys (`20231..20251`) and an automated pre-load referential-integrity assertion eliminates both warehouse defects. Downstream, the governed Looker Studio semantic layer binds KPIs strictly to four calculated-field rules:

```sql
-- 1. Non-Additive Weighted Institutional / Faculty Ratio (Replaces SUM(nilai_rasio))
Weighted_Ratio = SUM(jumlah_mahasiswa) / SUM(jumlah_dosen_penghitung_rasio)

-- 2. Composite Entity Grain Key (Eliminates S1/S2 Homonymous Program Collapse)
Prodi_Jenjang  = CONCAT(nama_program_studi, " (", jenjang, ")")

-- 3. Chronological Time Sort Key (Eliminates Alphabetical Semester Ordering)
Time_Sort_Key  = CAST(tahun AS NUMBER) * 10 + CASE WHEN semester = "Ganjil" THEN 1 ELSE 2 END

-- 4. Default Single-Semester Filter Control (Eliminates Semi-Additive Headcount Double-Counting)
Default_Filter: tahun_pelaporan = "Ganjil 2025"
```

### 3.5 Mathematical Formulations for Masking, VPI, and Budget-Constrained Staffing

Let $\mathcal{P}_u(t)$ represent all active programs with valid denominators ($D_{i,t} > 0$) in institution $u$ during semester $t$. True non-additive weighted ratio $R^{\text{weighted}}_{u,t}$, naive unweighted program mean $R^{\text{unweighted}}_{u,t}$, and relative aggregation error $\varepsilon_{u,t}$ are defined in Equations (1) to (3):

$$R^{\text{weighted}}_{u,t} = \frac{\sum_{i \in \mathcal{P}_u(t)} M_{i,t}}{\sum_{i \in \mathcal{P}_u(t)} D_{i,t}}$$

$$R^{\text{unweighted}}_{u,t} = \frac{1}{|\mathcal{P}_u(t)|} \sum_{i \in \mathcal{P}_u(t)} \frac{M_{i,t}}{D_{i,t}}$$

$$\varepsilon_{u,t} = \frac{\left| R^{\text{unweighted}}_{u,t} - R^{\text{weighted}}_{u,t} \right|}{R^{\text{weighted}}_{u,t}} \times 100\%$$

For any statutory threshold $\tau \in \{30, 45\}$, institution $u$ displays an aggregation masking effect in semester $t$ whenever its macro ratio complies with $\tau$ while at least one constituent program exceeds $\tau$, as formalized in Equation (4):

$$\text{Mask}_{u,t}(\tau) = \mathbb{I}\!\left( R^{\text{weighted}}_{u,t} \le \tau \;\land\; \max_{i \in \mathcal{P}_u(t)} r_{i,t} > \tau \right)$$

Under Indonesia's statutory dual-threshold framework, each program $i$ receives ceiling $\tau_i = 30$ for STEM, engineering, agriculture, architecture, or health sciences, and $\tau_i = 45$ for social sciences, humanities, or education. For national Tier 1 dual-threshold auditing across all 106 programs exceeding 1:30 in 2025/26 Odd, we apply a strict conservative rule aligned with Permenristekdikti No. 2/2016 and No. 51/2018. Teacher-training degrees prefixed with `Pendidikan` remain in Education (`1:45`). Engineering (`Teknik`), computing (`Informatika`, `Sistem Informasi`, `Teknologi Rekayasa`), health and medicine (`Kesehatan Masyarakat`, `Manajemen Informasi Kesehatan`, `Profesi Dokter`), architecture (`Arsitektur`), and agriculture (`Peternakan`, `Agroekoteknologi`) are classified under STEM (`1:30`).

Defining binary breach indicator $v_{i,t} = \mathbb{I}(r_{i,t} > \tau_i)$, the **Violation Persistence Index (VPI)** of program $i$ across its set of valid observed semesters $T_i$ is defined in Equation (5):

$$\text{VPI}_i = \frac{1}{|T_i|} \sum_{t \in T_i} v_{i,t}$$

Programs with $\text{VPI}_i = 1.00$ denote chronic structural violators across all observed terms; $0.40 \le \text{VPI}_i < 1.00$ identifies recurring overloads; and $0 < \text{VPI}_i < 0.40$ captures episodic surges.

For the latest reporting semester $t^*$, the minimum integer number of additional ratio-eligible permanent lecturers $\Delta D^*_{i,t^*}$ needed to restore strict compliance ($M_{i,t^*} / (D_{i,t^*} + \Delta D_{i,t^*}) \le \tau_i$) follows Equation (6):

$$\Delta D^*_{i,t^*} = \max\!\left( 0,\; \left\lceil \frac{M_{i,t^*}}{\tau_i} \right\rceil - D_{i,t^*} \right)$$

Under a fixed faculty headcount, compliant enrollment is bounded directly by $M^{\max}_{i,t^*} = \lfloor \tau_i \cdot D_{i,t^*} \rfloor$. Because public universities rarely secure unlimited hiring lines in a single fiscal year, we evaluate two constrained allocation policies across fiscal hiring budgets $B \in \{5, 8, 10, 15, 21\}$ against a single-threshold (`>1:45`) baseline: (a) **VPI-Priority Allocation**, ranking programs by descending $\text{VPI}_i$ and relative excess $(r_{i,t^*} - \tau_i)/\tau_i$ to eliminate chronic accreditation risk first; and (b) **Greedy Min-Cost Compliance**, ranking programs by ascending $\Delta D^*_{i,t^*}$ to clear the maximum count of violating programs per hired lecturer.

### 3.6 Nonparametric Statistical and Inequality Protocol

Higher education ratio distributions are heavily right-skewed and include extreme professional-cohort outliers, violating parametric normality assumptions. All hypothesis tests therefore use distribution-free nonparametric methods at $\alpha = 0.05$. National capacity differences across institutional types and degree levels are tested via Kruskal-Wallis $H$ statistics (Kruskal & Wallis, 1952). Disciplinary gaps between STEM and Social/Humanities clusters at UNSIL are evaluated with two-sided Mann-Whitney $U$ tests (Mann & Whitney, 1947), reporting rank-biserial effect sizes $r_{\text{rb}}$ via the simple difference formula (Kerby, 2014). Longitudinal shifts across complete five-semester UNSIL programs ($n = 31$) are tested via the repeated-measures Friedman $\chi^2$ test (Friedman, 1937). Distributional concentration is measured by the Gini index (Ceriani & Verme, 2012), reported both inclusive and exclusive of PPG outliers.

---

## 4. Results

### 4.1 Multi-Institutional ETL Data Quality Audit

Executing the six-step ETL quality gate on the Tier 1 raw PDDikti scrape (`prodi_raw.csv`, 16,564 records across 44 PTN-BLU institutions) exposed severe upstream defects. Table 2 details every defect class intercepted prior to warehouse loading.

**Table 2.** Deterministic ETL Data Quality Audit Across the National PTN-BLU Corpus (44 Institutions, 2023/24 Odd to 2025/26 Odd).

| ETL Quality Gate Stage | Observed Metric / Defect Class | Record Count | Share of Raw Corpus | Governance Resolution |
| :--- | :--- | :---: | :---: | :--- |
| Raw PDDikti Scrape | Total extracted program-semester rows (44 PTN-BLU) | 16,564 | 100.00% | Staged verbatim in raw layer (`prodi_raw.csv`) |
| Gate 1: DOM Drift Audit | Rows with shifted header metadata (`kode_pt="-"`, `"Jenjang"` in status, pagination strings in accreditation) | 16,364 | 98.79% | Quarantined drifted headers; reconciled via verified `univ_raw.csv` profiles |
| Gate 2: Exact Duplicates | Byte-identical rows from pagination retry loops | 100 | 0.60% | Removed deterministically |
| Gate 3: Key Collisions | Composite key collisions on `(univ, kode_prodi, period)` driven by `Alih Bentuk` restructuring | 672 | 4.06% | Resolved via status-priority rule (`Aktif > Alih Bentuk > Pembinaan > Tutup`), yielding 15,892 unique keys |
| Gate 4: Null Ratio Filter | Unparseable `"-"` ratio records (1,848 `Tutup`, 1,280 `Aktif`, 1,113 `Alih Bentuk`, 39 `Pembinaan`) | 4,280 | 25.84% | Excluded from active ratio analytics; logged for completeness tracking |
| Gate 5: Active Valid Panel | Verified active observations with valid $D > 0$ (42 PTN-BLU, 2,683 unique programs) | 12,181 | 73.54% | Loaded into `Fact_Kapasitas_Pendidikan` |
| Gate 5b: Arithmetic Check | Formula check $|r^{\text{scraped}} - M/D|$ across all 12,181 valid rows | Max = 0.0050; Median = 0.0023 | 100.00% pass | Confirms exact two-decimal rounding fidelity of PDDikti ratio fields |
| Gate 6: Outlier Tagging | Batch-intake PPG (`Pendidikan Profesi Guru`) observations | 42 | 0.34% of valid | Flagged (`is_ppg = True`) for inclusive and sensitivity-adjusted reporting |

Two operational lessons emerge immediately from Table 2. First, 98.79% of raw scraped rows (`16,364 / 16,564`) suffered DOM header-selector drift inside institutional profile headers, confirming that headless scrapes of non-API government portals cannot safely feed dimension tables without schema validation. Second, 672 composite-key collisions stemmed directly from administrative restructuring (`Alih Bentuk`), where legacy closed entities and successor active programs shared identical `kode_prodi` codes within the same term. Without status-prioritized deduplication, standard SQL joins create Cartesian fan-out and inflated student sums. By contrast, once inactive and missing-denominator records are gated, PDDikti's published ratios exhibit 100.0% arithmetic accuracy relative to $M / D$ (maximum error 0.0050).

### 4.2 National PTN-BLU Masking Proof, Non-Additive Error, and Statutory Audit

Table 3 summarizes the five-semester longitudinal capacity profile across all 12,181 verified active national records. Between 2023/24 Odd and 2025/26 Odd, ratio-eligible lecturer headcount across PTN-BLU institutions expanded by 25.46% (from 61,627 to 77,319). This recruitment wave lowered the national weighted ratio from 13.79 to 11.53 and reduced the share of programs exceeding 1:30 from 7.04% to 4.00%. Distributional inequality, however, moved in the opposite direction: excluding PPG outliers, the national Gini coefficient climbed steadily from 0.4408 in 2023/24 Odd to 0.4565 in 2025/26 Odd (reaching 0.5006 inclusive of PPG). Aggregate staffing growth eased average loads without correcting localized program bottlenecks.

**Table 3.** Five-Semester Longitudinal Capacity Profile of Indonesian PTN-BLU Institutions ($N = 12{,}181$ Verified Program-Semester Observations).

| Semester | Inst. | Active Programs | Total Students ($M$) | Ratio Lecturers ($D$) | Weighted Ratio ($\sum M/\sum D$) | Unweighted Mean (All) | Unweighted Mean (Excl. PPG) | Median Ratio (IQR) | Gini (All / Excl. PPG) | Programs $>1:30$ ($n$, %) | Programs $>1:45$ ($n$, %) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 2023/24 Odd | 39 | 2,286 | 849,596 | 61,627 | 13.79 | 13.45 | 13.00 | 10.18 (12.92) | 0.4574 / 0.4408 | 161 (7.04%) | 51 (2.23%) |
| 2023/24 Even | 40 | 2,318 | 798,612 | 57,187 | 13.96 | 14.00 | 13.37 | 10.54 (13.14) | 0.4683 / 0.4443 | 192 (8.28%) | 49 (2.11%) |
| 2024/25 Odd | 40 | 2,356 | 900,832 | 65,971 | 13.65 | 14.40 | 12.27 | 9.67 (11.90) | 0.5266 / 0.4489 | 161 (6.83%) | 56 (2.38%) |
| 2024/25 Even | 42 | 2,569 | 904,208 | 65,679 | 13.77 | 15.07 | 12.76 | 10.00 (12.92) | 0.5339 / 0.4514 | 193 (7.51%) | 51 (1.99%) |
| 2025/26 Odd | 42 | 2,652 | 891,119 | 77,319 | 11.53 | 11.49 | 10.55 | 8.27 (11.59) | 0.5006 / 0.4565 | 106 (4.00%) | 21 (0.79%) |

Evaluating Equation (4) across all 42 active PTN-BLU institutions in 2025/26 Odd proves that the **Macro-Micro Aggregation Masking Effect** is systemic across Indonesia's public university network (Figure 2a):

- **Universal Macro Compliance:** All 42 benchmarked institutions (100.0%) maintain a macro weighted ratio at or below 30.0 (range 4.62 to 25.83), signaling zero system-wide overload under institutional screening.
- **Threshold-Reference Masking:** Behind compliant macro scores, **57.14% (24/42 institutions)** operate at least one program exceeding 1:30 (`106` programs) and **16.67% (7/42 institutions)** operate at least one program exceeding 1:45 (`21` programs) in 2025/26 Odd. Over the full five-semester horizon, **71.43% (30/42)** masked `>1:30` programs and **54.76% (23/42)** masked `>1:45` programs.
- **Exact National Dual-Threshold Statutory Audit (2025/26 Odd):** Auditing all 106 programs exceeding 1:30 under Indonesia's conservative statutory taxonomy confirms **42 true dual-threshold breaches** (`41` excluding PPG) across **15 of 42 PTN-BLU institutions (35.71%)** (`14/42 = 33.33%` excluding Universitas Malikussaleh's PPG outlier). Compared to single `>1:45` auditing (21 programs across 7 institutions), dual-threshold logic **doubles national violation detection (+100.0%)**, uncovering 21 overloaded STEM/Health/Engineering/Agriculture programs trapped inside the `(30, 45]` blind zone. Eight entire institutions (`Politeknik Negeri Jember`, `Universitas Pattimura`, `Universitas Palangka Raya`, `Universitas Bengkulu`, `Politeknik Negeri Malang`, `Universitas Lampung`, `Universitas Sultan Ageng Tirtayasa`, and `Universitas Tadulako`) trigger zero `>1:45` alerts yet harbor hidden statutory STEM/Health breaches. Applying Equation (6) nationwide (excluding PPG) yields an exact national PTN-BLU deficit of **263 ratio-eligible lecturers** to reach 100% statutory compliance: **194 lecturers (73.8%)** for STEM/Health violations and **69 lecturers (26.2%)** for Social/Humanities violations.

![Figure 2. Macro-Micro Aggregation Masking Effect and Non-Additive Unweighted Ratio Distortion Across 42 PTN-BLU Institutions (2025/26 Odd).](figures/fig2_national_masking_effect.png)  
**Figure 2.** Macro-Micro Aggregation Masking Effect and Non-Additive Unweighted Ratio Distortion Across 42 PTN-BLU Institutions (2025/26 Odd).

Figure 2b and Table 4 simultaneously quantify Kimball's non-additive ratio distortion. Across the 42 institutions in 2025/26 Odd, naive unweighted averaging (Equation 2) yields a **9.66% median institutional error**. At **Universitas Malikussaleh**, a single batch PPG cohort (`2,500:1`) inflates the naive unweighted institutional mean to **61.51**, compared with its true weighted ratio of **17.28** (a **256.01% overestimation**). Across all five semesters, every one of the top ten extreme program ratios nationwide (552:1 to 3,029:1) belongs to PPG cohorts (`n = 42` rows), proving that dimensional warehouses must enforce both non-additive computation and professional-batch stratification.

**Table 4.** Top 10 PTN-BLU Institutions Ranked by Weighted Capacity Burden in 2025/26 Odd ($N = 42$ Active Institutions, Tier 1 Synchronized Snapshot).

| Rank | Institution Name | Type | Active Programs | Total Students | Ratio Lecturers | Weighted Ratio ($\sum M/\sum D$) | Unweighted Mean | Non-Additive Error ($\varepsilon$) | Max Program Ratio | Dual-Threshold Breaches (Excl. PPG) | Min. National Hires ($\Delta D^*$) |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | Universitas Cenderawasih | University | 82 | 41,425 | 1,604 | 25.83 | 20.91 | 19.05% | 79.63 | 14 | +177 |
| **2** | **Universitas Siliwangi (UNSIL)** | **University** | **37** | **19,320** | **767** | **25.19** | **22.62** | **10.19%** | **51.62** | **5** | **+12** |
| 3 | Universitas Nusa Cendana | University | 68 | 37,541 | 1,629 | 23.05 | 21.60 | 6.27% | 79.00 | 3 | +11 |
| 4 | Politeknik Negeri Padang | Polytechnic | 32 | 8,402 | 463 | 18.15 | 21.93 | 20.87% | 101.50 | 5 | +16 |
| 5 | UPN Veteran Yogyakarta | University | 35 | 22,694 | 1,297 | 17.50 | 16.25 | 7.14% | 47.00 | 1 | +3 |
| 6 | Politeknik Negeri Jember | Polytechnic | 39 | 11,664 | 673 | 17.33 | 16.48 | 4.89% | 34.50 | 3 | +6 |
| 7 | Universitas Malikussaleh | University | 50 | 21,855 | 1,265 | 17.28 | 61.51 | **256.01%** | 2,500.00* | 0 | 0 |
| 8 | Universitas Sultan Ageng Tirtayasa | University | 70 | 31,200 | 1,842 | 16.94 | 14.65 | 13.51% | 34.12 | 1 | +1 |
| 9 | Universitas Khairun | University | 52 | 21,445 | 1,399 | 15.33 | 13.61 | 11.25% | 49.46 | 3 | +25 |
| 10 | Universitas Palangka Raya | University | 62 | 21,124 | 1,696 | 12.46 | 10.06 | 19.24% | 39.63 | 1 | +3 |

*Note:* Table 4 reports synchronized Tier 1 snapshot values (`prodi_raw.csv`, 2025/26 Odd) for strict cross-university comparability. The asterisk (*) denotes Universitas Malikussaleh's batch `Pendidikan Profesi Guru` (PPG) row. Remaining dual-threshold hires outside the Top 10 occur at Universitas Pattimura (+4), Universitas Bengkulu (+2), Politeknik Negeri Malang (+1), Universitas Lampung (+1), and Universitas Tadulako (+1), totaling +263 hires nationally.

Nonparametric stratification explains why macro-level masking occurs so consistently (Figure 3). Kruskal-Wallis tests in 2025/26 Odd confirm significant differences across institutional categories ($H = 15.68$, $p = 3.95 \times 10^{-4}$: Universities weighted 11.73, Polytechnics 10.42, Institutes 9.19) and dramatic separation across the six academic degree levels ($H = 899.52$, $p = 3.38 \times 10^{-192}$). Undergraduate `S1` programs (`n = 1,370`; weighted ratio 13.94, median 12.50, IQR 11.52) generate **84.9% (90/106)** of all national `>1:30` ratios and **81.0% (17/21)** of all `>1:45` ratios. Conversely, Master's `S2` (`n = 519`; weighted 3.54, median 2.69) and Doctoral `S3` (`n = 133`; weighted 2.89, median 2.19) programs record zero ratios above 1:30. Pooling `S2` and `S3` lecturer supply into institutional averages mechanically conceals undergraduate crowding.

![Figure 3. Five-Semester National PTN-BLU Trajectory and Academic Degree-Level Capacity Stratification.](figures/fig3_national_longitudinal_degree.png)  
**Figure 3.** Five-Semester National PTN-BLU Trajectory and Academic Degree-Level Capacity Stratification.

### 4.3 Institutional Deep-Dive (UNSIL): Disparity, Ablation, and Constrained Hiring Frontier

Ranked second nationally in weighted capacity load (Table 4), Universitas Siliwangi provides a high-burden operational case using its finalized Tier 2 institutional warehouse (`master_looker_unsil.csv`, 201 rows, 41 `(program, degree)` pairs, 175 valid ratio observations).

#### 4.3.1 Longitudinal Trajectory and Disciplinary Disparity
Across five semesters, UNSIL's weighted institutional ratio moved from 24.77 (2023/24 Odd) to a peak of 29.57 (2024/25 Odd; 23,357 students / 790 ratio lecturers) before reaching 26.70 in 2025/26 Odd (20,480 students / 767 ratio lecturers across 37 valid programs). Intra-university inequality widened markedly over the same period, with the Gini index climbing from 0.3144 (2023/24 Odd) to 0.3924 (2025/26 Odd; peak 0.4015 in 2024/25 Even). Across the 31 study programs observed in all five terms, a Friedman repeated-measures test confirms significant temporal change ($\chi^2 = 16.03$, $p = 0.0030$).

Disciplinary disaggregation exposes sharp internal polarization (Figure 5a). Across all five semesters ($N = 175$), Social/Humanities programs ($n = 92$, mean 30.20, median 34.85) operate under heavier ratios than STEM/Health programs ($n = 83$, mean 17.56, median 17.97). A two-sided Mann-Whitney test confirms this gap ($U = 5{,}692.5$, $p = 2.15 \times 10^{-8}$) with a large rank-biserial effect size ($r_{\text{rb}} = 0.491$). In 2025/26 Odd alone ($n = 37$), the disparity persists ($U = 246.0$, $p = 0.0214$, $r_{\text{rb}} = 0.447$; Social mean 29.39 vs. STEM mean 17.85). Yet faculty rollups in Table 5 prove that STEM units face acute statutory pressure as well: the Faculty of Health Sciences (`FIK`, 2 STEM programs) operates at a weighted ratio of 35.02 with both programs violating the 1:30 ceiling, whereas the Faculty of Agriculture (`Faperta`, 6 STEM programs) sits comfortably at 9.90.

**Table 5.** Faculty-Level Capacity Profile and Dual-Threshold Compliance at Universitas Siliwangi (2025/26 Odd, Tier 2 Finalized Warehouse, $n = 37$ Active Valid Programs).

| Faculty | Active Programs | Students ($M$) | Ratio Lecturers ($D$) | Weighted Ratio ($\sum M/\sum D$) | Unweighted Mean | Max Program Ratio | Single $>1:45$ Violations | Dual-Threshold Violations (STEM $>30$ / Soc $>45$) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| FISIP (Social & Political Sciences) | 1 | 923 | 21 | 43.95 | 43.95 | 43.95 | 0 | 0 |
| FIK (Health Sciences, STEM) | 2 | 1,401 | 40 | 35.02 | 34.88 | 37.86 | 0 | **2** |
| FEB (Economics & Business) | 9 | 6,406 | 189 | 33.89 | 26.11 | 47.89 | 2 | 2 |
| FKIP (Teacher Training & Education) | 15 | 7,727 | 261 | 29.61 | 26.60 | 54.00 | 2 | 2 |
| FT (Engineering, STEM) | 4 | 2,369 | 89 | 26.62 | 25.99 | 33.61 | 0 | **1** |
| Faperta (Agriculture, STEM) | 6 | 1,654 | 167 | 9.90 | 6.61 | 14.32 | 0 | 0 |
| **UNSIL Total (2025/26 Odd)** | **37** | **20,480** | **767** | **26.70** | **24.09** | **54.00** | **4** | **7** |

#### 4.3.2 Governance Ablation and Violation Persistence Index (VPI)
Table 6 tests three governance regimes across UNSIL's 175 valid program-semester observations. Macro screening misses 100% of statutory violations. Uniform `>1:45` auditing misses **46.4% (13/28)** of five-semester violations and **42.9% (3/7)** of active 2025/26 Odd breaches, overlooking every overloaded STEM/Health program inside the `(30, 45]` interval (`Kesehatan Masyarakat`, `Informatika`, `Gizi`, `Pendidikan Biologi`, and `Pendidikan Fisika`). Implementing statutory dual-threshold logic raises detection sensitivity by **+86.7%** across five semesters (28 vs. 15) and **+75.0%** in the latest term (7 vs. 4). Figure 4 displays UNSIL's longitudinal compliance matrix across its top 22 programs, marking every dual-threshold breach with an asterisk (`*`).

**Table 6.** Governance Ablation Comparing Macro Screening, Uniform 1:45 Auditing, and Dual-Threshold BI Governance at UNSIL.

| Auditing Regime | 5-Semester Violations Detected (of 175 Obs.) | 2025/26 Odd Active Violations (of 37 Programs) | Missed Statutory Breaches (5-Sem / Latest) | Diagnostic Sensitivity vs. Statutory Ground Truth |
| :--- | :---: | :---: | :---: | :---: |
| Baseline A: Macro Institutional Ratio ($\le 30 / 45$) | 0 | 0 | 28 / 7 | 0.0% (complete masking) |
| Baseline B: Uniform Program Ceiling ($>1:45$ Only) | 15 | 4 | 13 (46.4%) / 3 (42.9%) | 53.6% (5-sem) / 57.1% (latest) |
| **Proposed: Dual-Threshold Kimball BI (STEM $>1:30$, Soc $>1:45$)** | **28 (+86.7%)** | **7 (+75.0%)** | **0 / 0** | **100.0% statutory alignment** |

![Figure 4. UNSIL Longitudinal Program-Level Ratio Matrix Showing Dual-Threshold Violations Across Five Semesters.](figures/fig4_unsil_compliance_heatmap.png)  
**Figure 4.** UNSIL Longitudinal Program-Level Ratio Matrix Showing Dual-Threshold Violations Across Five Semesters.

Table 7 ranks all 12 UNSIL programs recording at least one statutory breach over five semesters by VPI (Equation 5) alongside their exact 2025/26 Odd hiring requirement $\Delta D^*$ (Equation 6; Figure 5b). Two programs, `Pendidikan Masyarakat` (VPI = 1.00, Social limit 1:45, range 47.62 to 58.50) and `Kesehatan Masyarakat` (VPI = 1.00, STEM limit 1:30, range 31.67 to 43.94), violate statutory thresholds in all five semesters. Restoring 100% university-wide compliance requires **21 targeted ratio-eligible lecturers**: **12 hires (57.1%)** directed to three STEM/Health programs hidden from uniform `1:45` audits (`Kesehatan Masyarakat +6`, `Informatika +4`, `Gizi +2`) and **9 hires (42.9%)** directed to four Social/Humanities programs (`Pendidikan Sejarah +3`, `Manajemen +3`, `Pendidikan Masyarakat +2`, `Akuntansi +1`). Two compliant programs, `Ilmu Politik` (43.95 vs. 45.00) and `Pendidikan Fisika` (29.73 vs. 30.00), sit within 1.1 points of their caps and warrant immediate admissions monitoring.

**Table 7.** Violation Persistence Index (VPI) and Prescriptive Minimum-Hiring Allocation Across UNSIL Violating Programs (2023/24 Odd to 2025/26 Odd).

| Program Name (Degree) | Faculty | Cluster (Limit) | Violating / Valid Sem. | VPI | 5-Sem Mean (Min-Max) | 2025/26 Odd Students ($M$) | 2025/26 Odd Lecturers ($D$) | 2025/26 Odd Ratio | Min. Hires Needed ($\Delta D^*$) | Persistence Tier |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| Pendidikan Masyarakat (S1) | FKIP | Social (1:45) | 5 / 5 | **1.00** | 53.05 (47.62-58.50) | 611 | 12 | **50.92** | **+2** | Chronic (Priority 1) |
| Kesehatan Masyarakat (S1) | FIK | STEM (1:30) | 5 / 5 | **1.00** | 37.57 (31.67-43.94) | 795 | 21 | **37.86** | **+6** | Chronic (Priority 1) |
| Pendidikan Sejarah (S1) | FKIP | Social (1:45) | 3 / 5 | **0.60** | 44.76 (30.86-55.00) | 702 | 13 | **54.00** | **+3** | Recurring (Priority 2) |
| Pendidikan Biologi (S1) | FKIP | STEM (1:30) | 3 / 5 | 0.60 | 32.08 (28.29-36.47) | 679 | 24 | 28.29 | 0 | Recovered (Monitor) |
| Manajemen (S1) | FEB | Social (1:45) | 2 / 5 | **0.40** | 45.15 (40.92-48.23) | 1,772 | 37 | **47.89** | **+3** | Recurring (Priority 2) |
| Akuntansi (S1) | FEB | Social (1:45) | 2 / 5 | **0.40** | 41.83 (33.60-46.54) | 1,417 | 31 | **45.71** | **+1** | Recurring (Priority 2) |
| Informatika (S1) | FT | STEM (1:30) | 2 / 5 | **0.40** | 30.28 (27.77-33.61) | 941 | 28 | **33.61** | **+4** | Emerging (Priority 2) |
| Gizi (S1) | FIK | STEM (1:30) | 2 / 5 | **0.40** | 28.23 (22.60-33.40) | 606 | 19 | **31.89** | **+2** | Emerging (Priority 2) |
| Pendidikan Profesi Guru (Profesi) | FKIP | Social (1:45) | 1 / 4 | 0.25 | 17.97 (2.93-45.46) | N/A | N/A | N/A | 0 | Episodic (Batch PPG) |
| Ilmu Politik (S1) | FISIP | Social (1:45) | 1 / 5 | 0.20 | 41.38 (36.35-49.81) | 923 | 21 | 43.95 | 0 | Near-Threshold Watch |
| Ekonomi Pembangunan (S1) | FEB | Social (1:45) | 1 / 5 | 0.20 | 41.05 (32.74-49.08) | 1,375 | 35 | 39.29 | 0 | Episodic (Monitor) |
| Pendidikan Fisika (S1) | FKIP | STEM (1:30) | 1 / 5 | 0.20 | 27.17 (22.53-30.27) | 446 | 15 | 29.73 | 0 | Near-Threshold Watch |
| **Total Prescriptive Requirement** | N/A | N/A | **28** | N/A | N/A | N/A | N/A | N/A | **+21** | **7 Active Programs** |

*Note:* `N/A` cells for `Pendidikan Profesi Guru` reflect missing denominator records in 2025/26 Odd ($n = 4$ valid semesters).

![Figure 5. UNSIL Disciplinary Disparity Trajectory and Prescriptive Dual-Threshold Hiring Allocation.](figures/fig5_unsil_disparity_prescriptive.png)  
**Figure 5.** UNSIL Disciplinary Disparity Trajectory and Prescriptive Dual-Threshold Hiring Allocation.

#### 4.3.3 Budget-Constrained Prescriptive Hiring Frontier
Public universities rarely receive funding to clear all staffing deficits within one fiscal cycle. Table 8 evaluates our two dual-threshold constrained allocation policies against a single-threshold (`>1:45`) baseline across recruitment budgets $B \in \{5, 8, 10, 15, 21\}$.

**Table 8.** Budget-Constrained Prescriptive Staffing Comparison at UNSIL Across Fiscal Recruitment Ceilings (2025/26 Odd, 7 Active Violating Programs, 2 Chronic VPI = 1.00 Programs).

| Fiscal Hiring Budget ($B$) | Strategy 1: VPI-Priority Dual-Threshold (Cleared / Chronic / Excess Red.) | Strategy 2: Greedy Min-Cost Dual-Threshold (Cleared / Chronic / Excess Red.) | Baseline: Single $>1:45$ Audit Blind to STEM (Cleared / Chronic / Excess Red.) |
| :---: | :---: | :---: | :---: |
| $B = +5$ hires | 0/7 cleared; 0/2 chronic; 22.8% excess red. (`Kesmas +5`) | **3/7 cleared**; 1/2 chronic; 26.7% excess red. (`Akun +1`, `Penmas +2`, `Gizi +2`) | 2/7 cleared; 1/2 chronic; 46.8% excess red. |
| $B = +8$ hires | 2/7 cleared; **2/2 chronic (100%)**; 43.2% excess red. (`Kesmas +6`, `Penmas +2`) | **4/7 cleared**; 1/2 chronic; 55.0% excess red. (`+Sejarah +3`) | 3/7 cleared; 1/2 chronic; 55.9% excess red. |
| $B = +10$ hires | 2/7 cleared; **2/2 chronic (100%)**; **65.8% excess red.** (`+Sejarah +2`) | **4/7 cleared**; 1/2 chronic; 62.7% excess red. (`+Manaj +2`) | 4/7 cleared; 1/2 chronic; 58.1% excess red. (1 slot unguided) |
| $B = +15$ hires | 4/7 cleared; **2/2 chronic (100%)**; **82.8% excess red.** (`+Sejarah +3`, `Inf +4`) | **6/7 cleared**; 1/2 chronic; 75.4% excess red. (`+Manaj +3`, `Inf +4`) | 4/7 cleared; 1/2 chronic; 58.1% excess red. (6 slots unguided) |
| $B = +21$ hires | **7/7 cleared (100%)**; **2/2 chronic**; **100.0% excess red.** | **7/7 cleared (100%)**; **2/2 chronic**; **100.0% excess red.** | 4/7 cleared (57.1%); 1/2 chronic; 58.1% excess red. (12 slots unguided) |

Table 8 exposes a sharp executive trade-off. Under a tight budget of 8 hires, Strategy 1 (VPI-Priority) clears 100% of UNSIL's chronic five-semester violators (`Kesehatan Masyarakat +6`, `Pendidikan Masyarakat +2`), shielding the institution's two highest accreditation-risk programs. Under the same 8-hire cap, Strategy 2 (Greedy Min-Cost) maximizes immediate compliance breadth, clearing 4 of 7 active programs (`Akuntansi`, `Pendidikan Masyarakat`, `Gizi`, `Pendidikan Sejarah`). At 15 hires, Greedy Min-Cost brings 6 of 7 programs (85.7%) into compliance while VPI-Priority cuts total statutory excess by 82.8%. By contrast, the single-threshold baseline stalls permanently at 4 of 7 resolved programs and 58.1% excess reduction, leaving up to 12 hiring slots unguided because it cannot see STEM/Health violations.

### 4.4 Empirical Self-Service BI Audit: Semantic-Layer Failure Modes

Connecting the UNSIL analytical dataset (`master_looker_unsil.csv`) to a three-page Google Looker Studio prototype (Figure 6) and auditing every rendered scorecard against the Kimball Star Schema revealed **five concrete self-service BI semantic failure modes** (Table 9).

![Figure 6. Deployed Google Looker Studio Prototype Audit Highlighting Five Empirical Self-Service BI Semantic-Layer Failure Modes.](figures/fig6_looker_dashboard_composite.png)  
**Figure 6.** Deployed Google Looker Studio Prototype Audit Highlighting Five Empirical Self-Service BI Semantic-Layer Failure Modes.

**Table 9.** Empirical Audit of Five Self-Service BI Semantic-Layer Failure Modes in Google Looker Studio and Governed Remediation Controls.

| # | Semantic Failure Mode | Prototype Dashboard Evidence (Figure 6) | True Governed Value (2025/26 Odd) | Root Architectural Cause | Governed BI Remediation Control |
| :---: | :--- | :--- | :---: | :--- | :--- |
| 1 | Non-Additive Ratio Summation | Page 1 KPI card renders `Rata-Rata Rasio = 4,235.66` (sum of `nilai_rasio` across all 175 valid rows) | `26.70` | Default `SUM()` aggregation applied to non-additive ratio field | Calculated metric `SUM(jumlah_mahasiswa) / SUM(jumlah_dosen_penghitung_rasio)` |
| 2 | Semi-Additive Snapshot Double-Counting | Page 1 KPI card renders `Total Mahasiswa = 101,401` (sum across all 5 semesters) | `20,480` | Periodic snapshot headcount summed across time with no default period filter | Enforce mandatory single-semester default filter (`tahun_pelaporan = "Ganjil 2025"`) |
| 3 | Homonymous Entity Grain Collapse | Page 1 shows `Jumlah Prodi = 35`; Page 2 reports `Manajemen = 67.53` (2024/25 Odd) and `64.64` (2025/26 Odd); Page 3 ranks `Manajemen = 317.32` | `41` unique programs; `Manajemen S1 = 47.89`, `Manajemen S2 = 16.75` | Grouping by `nama_program_studi` merges 6 homonymous S1/S2 pairs (`Agribisnis`, `Agroteknologi`, `Manajemen`, `Pendidikan Geografi`, `Pendidikan Jasmani`, `Pendidikan Matematika`), inflating Manajemen by +35.0% | Bind all tables, filters, and distinct counts to composite key `Prodi_Jenjang` |
| 4 | Denominator Definition Mismatch | Page 1 shows `Total Dosen = 2,461` (5-term sum of `total_dosen`) | `767` ratio-eligible lecturers (`3,755` 5-term sum) | Substituting general HR headcount (`total_dosen`) for PDDikti statutory ratio denominator (`jumlah_dosen_penghitung_rasio`) | Separate HR headcount from statutory ratio denominator explicitly in semantic schema |
| 5 | Lexicographical Time-Axis Disorder | Page 1 & Page 3 x-axes sort text alphabetically: `Ganjil 2024 -> Ganjil 2025 -> Genap 2024 -> Ganjil 2023 -> Genap 2023` | `2023/24 Odd -> 2023/24 Even -> 2024/25 Odd -> 2024/25 Even -> 2025/26 Odd` | Text-typed `tahun_pelaporan` assigned as temporal axis sort key | Sort all temporal axes strictly by integer surrogate `Time_Sort_Key` (`20231..20251`) |

Every figure visible in the prototype screenshots reproduces exactly from raw table totals (`sum(jumlah_mahasiswa) = 101,401`; `sum(total_dosen) = 2,461`; `sum(nilai_rasio) = 4,235.66`; `nunique(nama_program_studi) = 35`; `Manajemen S1 [47.89] + S2 [16.75] = 64.64`; five-term S1+S2 sum = `317.32`). Enforcing the four governed semantic formulas in Section 3.4 eliminates all five discrepancies simultaneously, achieving exact `0.00` numerical parity between the Kimball warehouse and Looker Studio outputs.

---

## 5. Discussion

### 5.1 Theoretical Implications for BI and Higher Education Governance

Our national audit confirms that ecological fallacy (Robinson, 1950) and aggregation reversal (Simpson, 1951) actively impair capacity oversight across public university systems. Although 100.0% of Indonesia's 42 benchmarked PTN-BLU institutions appear compliant at the campus level in 2025/26 Odd, 57.14% carry programs above 1:30 and 35.71% conceal verified dual-threshold statutory violations. Kruskal-Wallis stratification ($H = 899.52$, $p = 3.38 \times 10^{-192}$) reveals the underlying mechanism: low-ratio Master's (`S2`, weighted 3.54) and Doctoral (`S3`, weighted 2.89) programs dilute overcrowded undergraduate `S1` cohorts (weighted 13.94), which account for 84.9% of all national `>1:30` overloads. These findings shift higher education analytics literature (Correa-Peralta et al., 2025; Stojanov & Daniel, 2024) beyond student-level prediction into structural institutional governance.

Equally significant, our Looker Studio audit provides empirical field verification of Kimball's fact-additivity principles (Kimball & Ross, 2013) and Alpar and Schulz's (2016) warnings regarding ungoverned self-service BI. Even when upstream ETL pipelines verify 100% formula fidelity, exposing flat analytical tables directly to self-service visual canvases without governed calculated fields triggers severe executive errors (`4,235.66` summed ratios and `+35.0%` homonymous program inflation). Realizing organizational value from BI systems (Trieu, 2017) requires pairing backend warehouse quality (Wixom & Watson, 2001) with strict presentation-layer semantic contracts.

### 5.2 Engineering Principles for Non-API Public Sector ETL Pipelines

Analysts working with public registries in emerging economies often confront portals lacking analytical APIs (Astuti et al., 2024). Auditing 16,564 PDDikti rows establishes three reusable engineering principles for public-sector ETL systems (Vassiliadis, 2009):

1. **Decouple Scraped Header Metadata from Transactional Tables.** Because 98.79% of raw scraped rows suffered header-selector drift while numeric table cells maintained 100% arithmetic fidelity (maximum discrepancy 0.0050), pipelines should validate entity master headers independently from transactional fact rows.
2. **Enforce Status-Aware Composite Keys for Restructuring Events.** Public university programs undergo periodic mergers and status conversions (`Alih Bentuk`) that reuse statutory codes within identical semesters (`672` collisions). Composite natural keys must combine institution ID, program code, degree level, and deterministic status precedence.
3. **Stratify Batch-Intake Outliers Instead of Discarding Them.** Teacher Professional Education (PPG) cohorts assign large national batches to small homebases, generating valid registry ratios up to 3,029:1 (`2,500:1` at Universitas Malikussaleh). Dropping PPG rows distorts official student totals, whereas naive pooling inflates unweighted institutional means by up to 256.01%. Tagging `is_ppg` inside `Dim_Prodi` enables transparent dual reporting across both full and regular degree portfolios.

### 5.3 Policy and Managerial Impact for PTN-BLU Universities and Regulators

For rectors, deans, and quality assurance boards, the dual-threshold framework converts statutory compliance from reactive audit paperwork into auditable recruitment planning. Nationally, uniform `1:45` checks miss half (21 of 42) of all confirmed PTN-BLU violations and overlook 73.8% (`194 of 263`) of the national minimum hiring requirement concentrated in STEM, engineering, and health fields. At UNSIL, uniform `1:45` audits miss three overcrowded STEM/Health programs (`Kesehatan Masyarakat`, `Informatika`, `Gizi`) that represent 57.1% (`12 of 21`) of the university's true recruitment deficit.

Guided by VPI rankings (Table 7) and the constrained budget frontier (Table 8), institutional leaders can align hiring with actual fiscal authority. Under a tight 8-hire ceiling, prioritizing chronic VPI = 1.00 programs (`Kesehatan Masyarakat +6`, `Pendidikan Masyarakat +2`) eliminates UNSIL's highest accreditation liabilities first. Alternatively, when leadership seeks rapid breadth across departments, Greedy Min-Cost allocation clears 4 of 7 violating programs with the same 8 hires. Pairing targeted civil-servant or BLU permanent lecturer recruitment (`CPNS`/`PPPK`/`Dosen Tetap BLU`) with temporary admissions ceilings ($M^{\max}_{i,t^*} = \lfloor \tau_i \cdot D_{i,t^*} \rfloor$) in near-threshold programs (`Ilmu Politik` at 43.95; `Pendidikan Fisika` at 29.73) prevents new violations before faculty onboarding completes. At the national policy tier, embedding non-additive weighted ratios and dual-threshold alerts inside PDDikti would eliminate macro-micro blindness across all Indonesian universities.

### 5.4 Scope Boundaries and Future Research Directions

Three explicit design boundaries define the scope of this study and motivate concrete next steps. First, our national dual-threshold classification assigns teacher-training degrees prefixed with `Pendidikan` conservatively to the 1:45 Education ceiling across the 42 PTN-BLU institutions; extending complete disciplinary taxonomy tagging to all 2,683 PTN-BLU programs and private universities (PTS) will support system-wide multi-year workforce modeling. Second, PDDikti records capture statutory headcounts (`jumlah_dosen_penghitung_rasio`) and active student totals without credit-hour teaching schedules, visiting adjunct contracts, or cross-departmental service courses; linking the Star Schema to campus Enterprise Resource Planning (ERP) scheduling tables will refine compliance auditing into credit-hour workload equilibrium. Third, our current prescriptive layer computes deterministic single-term minimum hires; coupling the dimensional warehouse with rolling enrollment forecasts will allow university planners to initiate lecturer recruitment 12 to 18 months ahead of projected threshold breaches.

---

## 6. Conclusion

Macro-level staffing indicators published by national higher education registries conceal localized program crowding and misdirect faculty recruitment budgets. Through a Design Science Research investigation spanning 44 Indonesian PTN-BLU institutions (16,564 raw scraped records; 12,181 verified active observations) and an operational Kimball Star Schema deployment at Universitas Siliwangi, this study demonstrates that credible capacity governance requires coordinated engineering across ETL validation, non-additive dimensional modeling, self-service semantic controls, and dual-threshold optimization.

Four verified findings anchor this contribution. First, extracting data from non-API public registries requires deterministic quality gates capable of catching 98.79% metadata drift and 672 restructuring key collisions prior to warehouse loading. Second, macro-micro aggregation masking is systemic: while 100.0% of 42 PTN-BLU institutions display compliant macro ratios below 30 in 2025/26 Odd (national weighted ratio 11.53), 57.14% operate programs above 1:30 and 35.71% mask verified dual-threshold statutory breaches requiring 263 targeted hires nationwide, while naive unweighted averaging introduces up to 256.01% distortion. Third, self-service BI tools connected without governed calculated metrics, composite `(program, degree)` keys, and chronological surrogate sorting trigger five reproducible semantic failure modes that corrupt executive KPIs. Fourth, enforcing Indonesia's statutory dual thresholds (1:30 STEM vs. 1:45 Social/Humanities) doubles national breach detection (+100.0%), expands active violation detection at UNSIL by 75.0% (7 vs. 4 programs), isolates two chronic 100% violating units via VPI, and maps exact Pareto hiring schedules across budgets of 5 to 21 lecturers. Together, these verified artifacts deliver a reproducible blueprint for transparent, evidence-based faculty governance in public higher education.

---

## Declarations

**Funding:** This research received no specific grant from funding agencies in the public, commercial, or not-for-profit sectors.

**Competing Interests:** The authors declare no competing financial or non-financial interests.

**Ethics Approval:** Not applicable; this study analyzes exclusively publicly accessible institutional registry records published by PDDikti.

**Declaration of AI-Assisted Technologies:** Generative AI tools were used strictly for English language editing, APA 7th reference auditing, and automated readability checks. All data extraction, ETL engineering, statistical computation, and analytical interpretations were executed and verified directly against source files by the authors.

**Data and Code Availability:** Processed national and institutional datasets, Kimball Star Schema CSVs, and Python verification scripts are available upon reasonable request during peer review and will be archived openly upon publication.

---

## References

Abdou, N., Karimi, A., Murarka, R., & Swarat, S. (2021). Rigorous data validation for accurate dashboards: Experience from a higher education institution. *IT Professional*, 23(3), 95–101. https://doi.org/10.1109/MITP.2021.3073799

Alpar, P., & Schulz, M. (2016). Self-service business intelligence. *Business & Information Systems Engineering*, 58(2), 151–155. https://doi.org/10.1007/s12599-016-0424-6

Astuti, H. M., Wibowo, R. P., & Herdiyanti, A. (2024). Towards the national higher education database in Indonesia: Challenges to data governance implementation from the perspective of a public university. *Procedia Computer Science*, 234, 1322–1331. https://doi.org/10.1016/j.procs.2024.03.130

Bakri, A. A., Vanchapo, A. R., Assery, S., Usulu, E. M., & Juli, L. (2023). The evaluation of PDDIKTI user acceptance using the unified theory of acceptance and use of technology approach. *Jurnal Informasi dan Teknologi*, 5(3), 31–35. https://doi.org/10.60083/jidt.v5i3.389

Ceriani, L., & Verme, P. (2012). The origins of the Gini index: Extracts from *Variabilità e Mutabilità* (1912) by Corrado Gini. *The Journal of Economic Inequality*, 10(3), 421–443. https://doi.org/10.1007/s10888-011-9188-x

Chaudhuri, S., Dayal, U., & Narasayya, V. R. (2011). An overview of business intelligence technology. *Communications of the ACM*, 54(8), 88–98. https://doi.org/10.1145/1978542.1978562

Chen, H., Chiang, R. H., & Storey, V. C. (2012). Business intelligence and analytics: From big data to big impact. *MIS Quarterly*, 36(4), 1165–1188. https://doi.org/10.2307/41703503

Chigbu, B. I., & Makapela, S. L. (2025). Data-driven leadership in higher education: Advancing sustainable development goals and inclusive transformation. *Sustainability*, 17(7), 3116. https://doi.org/10.3390/su17073116

Correa-Peralta, M., Vinueza-Martínez, J., & Castillo-Heredia, L. (2025). Evolution, topics and relevant research methodologies in business intelligence and data analysis in the academic management of higher education institutions: A literature review. *Results in Engineering*, 25, 103782. https://doi.org/10.1016/j.rineng.2024.103782

Elugbaju, W. K., Okeke, N. I., & Alabi, O. A. (2024). Conceptual framework for enhancing decision-making in higher education through data-driven governance. *Global Journal of Advanced Research and Reviews*, 2(2), 16–30. https://doi.org/10.58175/gjarr.2024.2.2.0055

Friedman, M. (1937). The use of ranks to avoid the assumption of normality implicit in the analysis of variance. *Journal of the American Statistical Association*, 32(200), 675–701. https://doi.org/10.1080/01621459.1937.10503522

Guorui, L. (2023). Practical analysis of data warehouse technology in college education management. *Academic Journal of Computing & Information Science*, 6(12), 132–137. https://doi.org/10.25236/AJCIS.2023.061215

Hamoud, A. K., Hussein, M. K., Alhilfi, Z., & Sabr, R. H. (2021). Implementing data-driven decision support system based on independent educational data mart. *International Journal of Electrical and Computer Engineering*, 11(6), 5301–5314. https://doi.org/10.11591/ijece.v11i6.pp5301-5314

Hevner, A. R., March, S. T., Park, J., & Ram, S. (2004). Design science in information systems research. *MIS Quarterly*, 28(1), 75–105. https://doi.org/10.2307/25148625

Inmon, W. H. (2005). *Building the data warehouse* (4th ed.). Wiley.

Ismaili, B., & Besimi, A. (2024). A data warehousing framework for predictive analytics in higher education: A focus on student at-risk identification. *SEEU Review*, 19(2), 43–57. https://doi.org/10.2478/seeur-2024-0020

Kerby, D. S. (2014). The simple difference formula: An approach to teaching nonparametric correlation. *Comprehensive Psychology*, 3, Article 1. https://doi.org/10.2466/11.IT.3.1

Kimball, R., & Ross, M. (2013). *The data warehouse toolkit: The definitive guide to dimensional modeling* (3rd ed.). Wiley.

Komarudin, M., Suharno, Mardiana, Despa, D., Septama, H. D., & Yulianti, T. (2023). Design of key performance indicator dashboard for Indonesian higher education based on One Data. In *2023 International Conference on Converging Technology in Electrical and Information Engineering (ICCTEIE)* (pp. 6–11). IEEE. https://doi.org/10.1109/ICCTEIE60099.2023.10366722

Kruskal, W. H., & Wallis, W. A. (1952). Use of ranks in one-criterion variance analysis. *Journal of the American Statistical Association*, 47(260), 583–621. https://doi.org/10.1080/01621459.1952.10483441

Lv, Y. (2025). Research on the application of data warehouse in education evaluation system. *International Journal of Cognitive Informatics and Natural Intelligence*, 19(1), 1–13. https://doi.org/10.4018/IJCINI.377804

Mann, H. B., & Whitney, D. R. (1947). On a test of whether one of two random variables is stochastically larger than the other. *The Annals of Mathematical Statistics*, 18(1), 50–60. https://doi.org/10.1214/aoms/1177730491

Ministry of Education and Culture of the Republic of Indonesia. (2020). *Peraturan Menteri Pendidikan dan Kebudayaan Nomor 3 Tahun 2020 tentang Standar Nasional Pendidikan Tinggi* [Regulation of the Minister of Education and Culture No. 3 of 2020 on National Standards of Higher Education]. Kemendikbud.

Ministry of Education, Culture, Research, and Technology of the Republic of Indonesia. (2023). *Peraturan Menteri Pendidikan, Kebudayaan, Riset, dan Teknologi Nomor 53 Tahun 2023 tentang Penjaminan Mutu Pendidikan Tinggi* [Regulation on Quality Assurance of Higher Education]. Kemendikbudristek.

Ministry of Research, Technology, and Higher Education of the Republic of Indonesia. (2016). *Peraturan Menteri Riset, Teknologi, dan Pendidikan Tinggi Nomor 2 Tahun 2016 tentang Perubahan atas Peraturan Menteri Riset, Teknologi, dan Pendidikan Tinggi Nomor 26 Tahun 2015 tentang Registrasi Pendidik pada Perguruan Tinggi* [Regulation on Educator Registration in Higher Education Institutions]. Kemenristekdikti.

Ministry of Research, Technology, and Higher Education of the Republic of Indonesia. (2018). *Peraturan Menteri Riset, Teknologi, dan Pendidikan Tinggi Nomor 51 Tahun 2018 tentang Pendirian, Perubahan, Pembubaran Perguruan Tinggi Negeri, dan Pendirian, Perubahan, Pencabutan Izin Perguruan Tinggi Swasta* [Regulation on Establishment, Modification, and Revocation of Higher Education Institutions]. Kemenristekdikti.

Moss, L. T., & Atre, S. (2003). *Business intelligence roadmap: The complete project lifecycle for decision-support applications*. Addison-Wesley Professional.

Peffers, K., Tuunanen, T., Rothenberger, M. A., & Chatterjee, S. (2007). A design science research methodology for information systems research. *Journal of Management Information Systems*, 24(3), 45–77. https://doi.org/10.2753/MIS0742-1222240302

Robinson, W. S. (1950). Ecological correlations and the behavior of individuals. *American Sociological Review*, 15(3), 351–357. https://doi.org/10.2307/2087176

Rodzi, N. A. H. M., Othman, M. S., & Yusuf, L. M. (2015). Significance of data integration and ETL in business intelligence framework for higher education. In *2015 International Conference on Science in Information Technology (ICSITech)* (pp. 181–186). IEEE. https://doi.org/10.1109/ICSITech.2015.7407800

Santi, R. P., & Putra, H. (2018). A systematic literature review of business intelligence technology, contribution and application for higher education. In *2018 International Conference on Information Technology Systems and Innovation (ICITSI)* (pp. 404–409). IEEE. https://doi.org/10.1109/ICITSI.2018.8696019

Sequeira, R., Reis, A., Alves, P., & Branco, F. (2024). Roadmap for implementing business intelligence systems in higher education institutions: Systematic literature review. *Information*, 15(4), 208. https://doi.org/10.3390/info15040208

Simpson, E. H. (1951). The interpretation of interaction in contingency tables. *Journal of the Royal Statistical Society: Series B (Methodological)*, 13(2), 238–241. https://doi.org/10.1111/j.2517-6161.1951.tb00088.x

Sorour, A., & Atkins, A. (2025). Developing BI scorecards for assessing higher education quality dashboards using human-computer interaction concept: A case study. *Cloud Computing and Data Science*, 6(1), 35–53. https://doi.org/10.37256/ccds.6120255631

Stojanov, A., & Daniel, B. K. (2024). A decade of research into the application of big data and analytics in higher education: A systematic review of the literature. *Education and Information Technologies*, 29, 5807–5831. https://doi.org/10.1007/s10639-023-12033-8

Trieu, V.-H. (2017). Getting value from business intelligence systems: A review and research agenda. *Decision Support Systems*, 93, 111–124. https://doi.org/10.1016/j.dss.2016.09.019

Vassiliadis, P. (2009). A survey of extract-transform-load technology. *International Journal of Data Warehousing and Mining*, 5(3), 1–27. https://doi.org/10.4018/jdwm.2009070101

Wixom, B. H., & Watson, H. J. (2001). An empirical investigation of the factors affecting data warehousing success. *MIS Quarterly*, 25(1), 17–41. https://doi.org/10.2307/3250957

Xu, Q. (2025). Study on educational decision support system integrating big data analysis and visualization. In *Proceedings of the 2025 3rd International Conference on Educational Knowledge and Informatization (EKI '25)* (pp. 500–505). Association for Computing Machinery. https://doi.org/10.1145/3765325.3765408

Yunita, A., Santoso, H. B., & Hasibuan, Z. A. (2022). 'Everything is data': Towards one big data ecosystem using multiple sources of data on higher education in Indonesia. *Journal of Big Data*, 9, Article 91. https://doi.org/10.1186/s40537-022-00639-7
