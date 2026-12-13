# Exact Dynamic Programming and Convex Marginal Solvers for Multi-Objective Constrained Faculty Allocation in Higher Education Business Intelligence

**Authors (Camera-Ready; Remove for Double-Blind Conferences):**  
Fauzi Noorsyabani\*, Acep Irham Gufroni, and Andi Nur Rachman  
*Department of Information Systems, Faculty of Engineering, Universitas Siliwangi, Tasikmalaya 46196, Indonesia*  
*Corresponding email: career.fauzinoorsyabani@gmail.com / 227007042@student.unsil.ac.id*

---

## Abstract
Public university systems struggle to resolve program-level lecturer-to-student ratio violations under strict annual civil-service hiring budgets. Existing higher education business intelligence (BI) platforms emphasize descriptive scorecards or student risk prediction, leaving constrained staffing allocation unaddressed. This paper formulates the Multi-Objective Constrained Lecturer Allocation Problem (MOCLAP) over a dual-threshold BI warehouse enforcing Indonesia's statutory ceilings (1:30 for STEM and health; 1:45 for social sciences and humanities). We benchmark three exact solvers: 0-1 Knapsack Dynamic Programming maximizing compliant programs (DP-MaxCompliance), Dynamic Programming maximizing beneficiary student reach (DP-MaxStudents), and a separable convex marginal solver minimizing total relative overload (Convex-MinOverload). All solvers are evaluated against a persistence-weighted heuristic (VPI-SeverityFirst) and a uniform 1:45 baseline across 41 non-PPG violating programs spanning 14 Indonesian PTN-BLU universities (37,846 affected students; deficit 263 lecturers) and Universitas Siliwangi (7 programs; 6,844 students; 21 lecturers). Every exact solver executes in under 3.7 ms. At 38.0% of the national deficit (B = 100 hires), DP-MaxCompliance clears 80.5% (33/41) of violating programs, DP-MaxStudents lifts 69.9% (26,458) of affected students into compliance, and Convex-MinOverload cuts total relative overload by 73.69%. The uniform 1:45 baseline saturates at 29.3% compliance even under full funding.

**Index Terms:** Business intelligence, combinatorial optimization, dynamic programming, higher education decision support, prescriptive analytics, resource allocation.

---

## I. Introduction

Business intelligence (BI) architectures are rapidly advancing from descriptive dashboards toward prescriptive analytics capable of generating optimal resource allocation decisions under real-world operational constraints [1], [2], [3]. Within public higher education, universities must comply with statutory lecturer-to-student ratio ceilings to preserve accreditation and instructional quality. In Indonesia, ministerial statutes enforce differentiated disciplinary ceilings: 1:30 for science, technology, engineering, mathematics, agriculture, architecture, and health sciences (STEM), and 1:45 for social sciences, humanities, economics, law, and education [4], [5].

Despite widespread BI adoption across universities, systematic reviews demonstrate that educational analytics research remains heavily concentrated on student dropout prediction and descriptive visual monitoring rather than prescriptive faculty optimization [6], [7], [8]. Existing Indonesian higher education studies examine registry governance barriers [9] or general evaluation dashboards [10], leaving institutional planners without algorithmic tools to allocate scarce annual hiring lines (`CPNS`, `PPPK`, or Public Service Agency contract lecturers) across dozens of competing overloaded departments. When decision makers rely on single-threshold (`>1:45`) ad-hoc screening or manual ranking, high-demand STEM programs breaching the 1:30 ceiling go unfunded while limited hiring budgets yield suboptimal compliance gains.

This paper bridges dimensional BI engineering [11], [12] and combinatorial optimization [13], [14] by formulating and solving the **Multi-Objective Constrained Lecturer Allocation Problem (MOCLAP)** directly atop an operational higher education data warehouse. Specifically, this study makes three engineering contributions:

1. **Formal Multi-Objective Formulation (MOCLAP):** We define three explicit, competing governance objectives under an integer hiring cap $B$: maximizing full statutory program compliance ($f_1$), minimizing total relative statutory overload via separable convex marginal reduction ($f_2$), and maximizing total enrolled students lifted into compliant programs ($f_3$).
2. **Sub-4-Millisecond Exact Solvers:** We implement exact 0-1 Knapsack Dynamic Programming solvers (`DP-MaxCompliance` and `DP-MaxStudents`, complexity $O(n B)$) alongside an exact unit-step convex marginal optimizer (`Convex-MinOverload`, complexity $O(B \log n)$), proving optimality conditions for separable convex ratio decay.
3. **National Multi-University and Institutional Benchmarking:** We benchmark five algorithms across two real empirical datasets extracted from Indonesia's National Higher Education Database (PDDikti, 2025/26 Odd): (a) a national 14-university PTN-BLU cohort containing 41 non-PPG statutory violations affecting 37,846 students ($B \in [10, 263]$), and (b) a five-semester longitudinal cohort at Universitas Siliwangi (UNSIL, 7 active violations affecting 6,844 students, $B \in [3, 21]$) incorporating a Violation Persistence Index (VPI).

The remainder of this paper is organized as follows. Section II reviews prescriptive analytics in BI and discrete resource allocation theory. Section III details the mathematical MOCLAP formulation and exact solver algorithms. Section IV presents empirical benchmark results across national and institutional budgets. Section V discusses managerial trade-offs and system integration. Section VI concludes.

---

## II. Related Work

### A. Prescriptive Analytics in Business Intelligence

Foundational BI literature distinguishes descriptive reporting from predictive modeling and prescriptive optimization [11], [15]. Lepenioti et al. [1] and Wissuchek and Zschech [3] reviewed prescriptive analytics systems across enterprise domains, observing that true prescriptive engines combine structured warehouse data with mathematical optimization to output actionable integer decisions. Bertsimas and Kallus [2] and Bertsimas and Van Parys [16] formalized rigorous optimization pipelines connecting empirical data directly to decision quality under operational constraints. Extending prescriptive architectures to interactive multi-objective trade-offs, Lepenioti et al. [17] showed how human-augmented models align algorithmic recommendations with executive preferences, while Kawas et al. [18] applied prescriptive optimization to constrained team-to-demand allocation in enterprise operations. In higher education, however, bibliometric surveys by Correa-Peralta et al. [7] and Stojanov and Daniel [6] confirm that administrative BI rarely progresses beyond descriptive scorecards [8], [10], and recent Indonesian One Data university dashboards [19] focus on standardized KPI tracking rather than resource-constrained staffing optimization.

### B. Combinatorial Resource Allocation and Discrete Convexity

Allocating integer lecturer slots across competing academic units maps directly onto two classical combinatorial structures. First, maximizing the count of fully compliant programs ($f_1$) or total students inside compliant programs ($f_3$) subject to an integer hiring budget $B$ reduces to the exact 0-1 Knapsack Problem [13], where each violating program $i$ carries exact integer cost $c_i = \Delta D^*_i$ and utility weight $w_i \in \{1, M_i\}$. Related IEEE resource-allocation studies also formulate constrained assignment through nonlinear knapsack structures [20]. Because institutional and national hiring budgets $B$ are bounded integers ($B \le 500$), pseudo-polynomial dynamic programming achieves guaranteed global optimality in milliseconds. Second, minimizing continuous residual statutory overload across fractional allocations maps to the Separable Convex Resource Allocation Problem studied by Katoh and Ibaraki [14]. Because student-to-lecturer ratio decay $M_i / (D_i + x_i)$ is strictly decreasing and strictly convex in integer hires $x_i \ge 0$, greedy unit-increment allocation by maximum marginal decrease is provably globally optimal for $f_2$. Within higher education systems engineering, early state-space modeling linked university staffing capacity to student distributions across disciplines [21], and recent optimization research allocates instructional technology budgets across campus services [22], yet exact dual-threshold faculty hiring solvers grounded in national BI warehouses remain absent.

---

## III. System Architecture and Mathematical Formulation

### A. BI Data Warehouse Input Layer

Following Design Science Research principles [23], [24] and Kimball dimensional modeling [12], raw PDDikti extracts covering 44 Indonesian PTN-BLU institutions over five terms (2023/24 Odd to 2025/26 Odd; 16,564 rows) undergo deterministic deduplication, denominator checking ($D_i > 0$), and batch-cohort stratification (`is_ppg` flag isolating single-lecturer Teacher Professional Education batches). Auditing 2,652 active programs across 42 valid institutions in 2025/26 Odd under Indonesia's conservative dual-threshold taxonomy [4], [5] isolates **41 active non-PPG violating programs across 14 PTN-BLU institutions** (29 STEM/Health breaching 1:30; 12 Social/Humanities breaching 1:45). These breaches affect **37,846 enrolled students**. Independently, UNSIL's finalized institutional warehouse captures **7 active violating programs** (3 STEM/Health, 4 Social/Humanities) affecting **6,844 students**. Five-semester historical tracking also yields each UNSIL program's Violation Persistence Index $\text{VPI}_i \in [0, 1]$.

### B. Formal MOCLAP Mathematical Model

Let $\mathcal{V} = \{1, \dots, n\}$ denote the set of active study programs breaching their statutory ceiling $\tau_i \in \{30, 45\}$ in reporting term $t^*$, with active enrollment $M_i > 0$, current ratio-eligible permanent lecturers $D_i > 0$, and initial ratio $r_i(0) = M_i / D_i > \tau_i$. The minimum integer hires needed for program $i$ to satisfy $M_i / (D_i + x_i) \le \tau_i$ is defined in (1):

$$c_i = \Delta D^*_i = \left\lceil \frac{M_i}{\tau_i} \right\rceil - D_i \ge 1$$

Let integer decision variable $x_i \in \{0, 1, \dots, c_i\}$ represent the new permanent lecturers assigned to program $i$, subject to total fiscal hiring budget $B \in \mathbb{Z}_{>0}$ in (2):

$$\sum_{i=1}^{n} x_i \le B, \quad x_i \in \{0, 1, \dots, c_i\}$$

The post-allocation ratio is $r_i(x_i) = M_i / (D_i + x_i)$, and binary compliance indicator is $y_i(x_i) = \mathbb{I}(r_i(x_i) \le \tau_i)$. Relative statutory overload for program $i$ is defined in (3):

$$g_i(x_i) = \max\!\left(0,\; \frac{r_i(x_i) - \tau_i}{\tau_i}\right)$$

MOCLAP evaluates three governance objectives simultaneously in (4)–(6):

$$\max \; f_1(x) = \sum_{i=1}^{n} y_i(x_i) \quad \text{(Compliant Program Count)}$$

$$\min \; f_2(x) = \sum_{i=1}^{n} g_i(x_i) \quad \text{(Total Relative Statutory Overload)}$$

$$\max \; f_3(x) = \sum_{i=1}^{n} M_i \cdot y_i(x_i) \quad \text{(Beneficiary Student Reach)}$$

For interpretability across datasets, $f_2(x)$ is reported as percentage overload reduction $\text{OR}(x) = [1 - f_2(x)/f_2(0)] \times 100\%$.

### C. Optimality Property and Benchmarked Algorithms

**Proposition 1 (Discrete Convexity of $g_i$).** For every program $i \in \mathcal{V}$ and integer $x_i \in \{0, \dots, c_i - 1\}$, the marginal overload drop $\delta_i(x_i) = g_i(x_i) - g_i(x_i + 1)$ is strictly decreasing in $x_i$.

*Proof sketch:* On the active violating domain $x_i \le c_i - 2$, $r_i(x_i) > \tau_i$ and $r_i(x_i+1) > \tau_i$, so $\delta_i(x_i) = \frac{M_i}{\tau_i}\left(\frac{1}{D_i+x_i} - \frac{1}{D_i+x_i+1}\right) = \frac{M_i}{\tau_i (D_i+x_i)(D_i+x_i+1)}$, which strictly decreases with $x_i$. At the final clearing hire $x_i = c_i - 1$, $g_i(c_i) = 0$ truncates the remaining excess from above, preserving non-increasing marginal increments. By Katoh and Ibaraki's theorem for separable convex allocation [14], iteratively assigning each unit hire to $\arg\max_i \delta_i(x_i)$ guarantees global optimality for $f_2(x)$.

We benchmark five algorithms across identical fiscal budgets:
1. **DP-MaxCompliance (Exact $f_1$):** 0-1 Knapsack dynamic programming maximizing $f_1(x)$ with secondary tie-breaker maximizing $f_3(x)$ in $O(n B)$ time, assigning any residual budget below $\min c_i$ via $\arg\max_i \delta_i(x_i)$.
2. **DP-MaxStudents (Exact $f_3$):** 0-1 Knapsack dynamic programming maximizing $f_3(x)$ with secondary tie-breaker maximizing $f_1(x)$ in $O(n B)$ time.
3. **Convex-MinOverload (Exact $f_2$):** Unit-step marginal greedy optimizer selecting $\arg\max_{i: x_i < c_i} \delta_i(x_i)$ at each budget step $1 \dots B$ in $O(B \log n)$ time.
4. **VPI-SeverityFirst (Heuristic):** Prioritizes programs sequentially by descending historical persistence $\text{VPI}_i$ and initial relative excess $g_i(0)$, allocating full $c_i$ before moving to the next unit.
5. **Baseline-Single45 (Status-Quo Audit):** Reflects conventional Indonesian uniform `>1:45` oversight, perceiving violations only when $r_i(0) > 45$ and capping allocations at $\lceil M_i/45 \rceil - D_i$, leaving STEM breaches in $(30, 45]$ completely unfunded.

---

## IV. Experimental Results

All solvers were implemented in Python 3.14 and executed on a standard consumer workstation to verify practical deployment speed inside lightweight university BI pipelines.

### A. National 14-University PTN-BLU Optimization Benchmark

Table I compares all five algorithms across the 41 national non-PPG violating programs ($37{,}846$ enrolled students; full compliance budget $B_{\max} = 263$ lecturers), while Fig. 1 plots the complete three-objective Pareto frontier across $B \in \{10, 25, 50, 75, 100, 150, 200, 263\}$.

**Table I.** National PTN-BLU Multi-Objective Allocation Benchmark Across Fiscal Budgets ($n = 41$ Violating Programs, 14 Institutions, 37,846 Affected Students).

| Budget ($B$) | Algorithm | Cleared Programs ($f_1$, %) | Beneficiary Students ($f_3$, %) | Overload Red. ($\text{OR}$, %) | Runtime (ms) |
| :---: | :--- | :---: | :---: | :---: | :---: |
| **$B = 25$** | DP-MaxCompliance | **17 / 41 (41.5%)** | 12,499 (33.0%) | 8.18% | 0.350 |
| *(9.5% of max)* | DP-MaxStudents | 14 / 41 (34.1%) | **13,392 (35.4%)** | 6.32% | 0.338 |
| | Convex-MinOverload | 2 / 41 (4.9%) | 437 (1.2%) | **39.86%** | 0.504 |
| | VPI-SeverityFirst | 1 / 41 (2.4%) | 203 (0.5%) | 21.20% | 0.019 |
| | Baseline-Single45 | 2 / 41 (4.9%) | 2,145 (5.7%) | 26.52% | 0.015 |
| **$B = 50$** | DP-MaxCompliance | **24 / 41 (58.5%)** | 18,016 (47.6%) | 17.35% | 0.703 |
| *(19.0% of max)* | DP-MaxStudents | 22 / 41 (53.7%) | **19,348 (51.1%)** | 14.90% | 0.693 |
| | Convex-MinOverload | 4 / 41 (9.8%) | 1,827 (4.8%) | **53.84%** | 0.982 |
| | VPI-SeverityFirst | 1 / 41 (2.4%) | 203 (0.5%) | 23.74% | 0.018 |
| | Baseline-Single45 | 3 / 41 (7.3%) | 5,329 (14.1%) | 30.47% | 0.012 |
| **$B = 100$** | DP-MaxCompliance | **33 / 41 (80.5%)** | 25,200 (66.6%) | 43.16% | 1.500 |
| *(38.0% of max)* | DP-MaxStudents | 30 / 41 (73.2%) | **26,458 (69.9%)** | 37.05% | 1.423 |
| | Convex-MinOverload | 8 / 41 (19.5%) | 3,065 (8.1%) | **73.69%** | 1.834 |
| | VPI-SeverityFirst | 4 / 41 (9.8%) | 5,671 (15.0%) | 40.82% | 0.018 |
| | Baseline-Single45 | 8 / 41 (19.5%) | 10,755 (28.4%) | 49.95% | 0.012 |
| **$B = 150$** | DP-MaxCompliance | **37 / 41 (90.2%)** | 28,619 (75.6%) | 81.24% | 2.258 |
| *(57.0% of max)* | DP-MaxStudents | 35 / 41 (85.4%) | **30,896 (81.6%)** | 52.83% | 2.125 |
| | Convex-MinOverload | 15 / 41 (36.6%) | 6,887 (18.2%) | **86.86%** | 2.560 |
| | VPI-SeverityFirst | 8 / 41 (19.5%) | 9,258 (24.5%) | 63.65% | 0.022 |
| | Baseline-Single45 | 12 / 41 (29.3%) | 14,475 (38.2%) | 54.80% | 0.014 |
| **$B = 263$** | All 4 Dual-Threshold Solvers | **41 / 41 (100.0%)** | **37,846 (100.0%)** | **100.00%** | 0.019–3.626 |
| *(100% of max)* | Baseline-Single45 | 12 / 41 (29.3%) | 14,475 (38.2%) | 54.80% | 0.013 |

![Fig. 1. National PTN-BLU multi-objective Pareto frontier across fiscal hiring budgets B = 10 to 263.](figures/p3_fig1_national_moclap_frontier.png)  
**Fig. 1.** National PTN-BLU multi-objective Pareto frontier across fiscal hiring budgets $B = 10$ to $263$ ($n = 41$ violating programs, 37,846 affected students).

Three strong empirical findings emerge from Table I and Fig. 1:
1. **High Marginal Yield Under Severe Scarcity:** Funding only **19.0% of the national deficit ($B = 50$ hires)** enables `DP-MaxCompliance` to clear **58.5% (24/41)** of all violating programs nationwide and `DP-MaxStudents` to lift **51.1% (19,348/37,846)** of all overloaded students into statutory compliance. At **38.0% budget ($B = 100$ hires)**, `DP-MaxCompliance` clears **80.5% (33/41)** of programs and `DP-MaxStudents` reaches **69.9% (26,458)** of students.
2. **Sharp Structural Trade-Off Between Binary Clearance and Severity Smoothing:** At $B = 100$, `Convex-MinOverload` achieves **73.69%** total overload reduction compared with 43.16% for `DP-MaxCompliance`, because convex marginal steps prioritize extreme outliers first (such as `Teknik Komputer D3` at Politeknik Negeri Padang, ratio 101.5:1) rather than closing smaller near-threshold gaps. Conversely, `DP-MaxCompliance` clears **4.1× more programs** (33 vs. 8) at identical cost.
3. **Permanent Saturation of Single-Threshold Governance:** Because `Baseline-Single45` cannot observe the 21 STEM/Health programs in $(30, 45]$ and under-allocates STEM programs exceeding 1:45 (treating their cap as 45 instead of 30), it hits a hard ceiling at **29.3% (12/41)** cleared programs, **38.2% (14,475)** beneficiary students, and **54.80%** overload reduction even when granted all 263 hiring lines. Every exact solver executes in **0.34 ms to 3.63 ms**, enabling real-time interactive "what-if" sliders inside web BI dashboards.

### B. Institutional Longitudinal Benchmark (UNSIL)

Table II and Fig. 2 evaluate the five solvers on Universitas Siliwangi's finalized Tier 2 dataset (7 active violating programs affecting 6,844 enrolled students; $B_{\max} = 21$ hires), where five-semester persistence tracking distinguishes two chronic VPI = 1.00 units (`Kesehatan Masyarakat` +6 and `Pendidikan Masyarakat` +2).

**Table II.** UNSIL Constrained Allocation Benchmark Including Five-Semester Chronic Risk Clearance ($n = 7$ Violating Programs, 2 Chronic VPI = 1.00 Programs, 6,844 Students).

| Budget ($B$) | Algorithm | Cleared ($f_1$) | Chronic Cleared | Beneficiary Students ($f_3$, %) | Overload Red. ($\text{OR}$, %) |
| :---: | :--- | :---: | :---: | :---: | :---: |
| **$B = 5$** | DP-MaxCompliance | **3 / 7** | 1 / 2 | 2,634 (38.5%) | 24.56% |
| | DP-MaxStudents | 2 / 7 | 0 / 2 | **3,189 (46.6%)** | 19.50% |
| | Convex-MinOverload | 0 / 7 | 0 / 2 | 0 (0.0%) | **41.73%** |
| | VPI-SeverityFirst | 0 / 7 | 0 / 2 | 0 (0.0%) | 28.32% |
| | Baseline-Single45 | 2 / 7 | 1 / 2 | 1,313 (19.2%) | 38.69% |
| **$B = 8$** | DP-MaxCompliance / Students | **4 / 7** | 1 / 2 | **4,406 (64.4%)** | 32.06% |
| | Convex-MinOverload | 1 / 7 | 1 / 2 | 611 (8.9%) | **58.63%** |
| | VPI-SeverityFirst | 2 / 7 | **2 / 2 (100%)** | 1,406 (20.5%) | 45.91% |
| | Baseline-Single45 | 3 / 7 | 1 / 2 | 3,085 (45.1%) | 46.19% |
| **$B = 15$** | DP-MaxCompliance / Students | **6 / 7** | 1 / 2 | **6,049 (88.4%)** | 69.43% |
| | Convex-MinOverload | 2 / 7 | 1 / 2 | 1,313 (19.2%) | **89.14%** |
| | VPI-SeverityFirst | 4 / 7 | **2 / 2 (100%)** | 3,049 (44.5%) | 83.29% |
| | Baseline-Single45 | 4 / 7 | 1 / 2 | 4,502 (65.8%) | 48.03% |
| **$B = 21$** | All 4 Dual-Threshold Solvers | **7 / 7** | **2 / 2** | **6,844 (100.0%)** | **100.00%** |
| | Baseline-Single45 | 4 / 7 | 1 / 2 | 4,502 (65.8%) | 48.03% |

![Fig. 2. UNSIL beneficiary student reach and relative overload reduction across budgets B = 3 to 21.](figures/p3_fig2_unsil_algorithm_comparison.png)  
**Fig. 2.** UNSIL beneficiary student reach and relative overload reduction across hiring budgets $B = 3$ to $21$ ($n = 7$ violating programs, 6,844 affected students).

Table II confirms that no single scalar objective dominates under tight university budgets. At $B = 5$ hires, `DP-MaxStudents` lifts **46.6% (3,189)** of UNSIL's overloaded students into compliant programs (`Manajemen +3`, `Akuntansi +1`), whereas `DP-MaxCompliance` clears 3 programs (`Akuntansi +1`, `Pendidikan Masyarakat +2`, `Gizi +2`) and `Convex-MinOverload` achieves 41.73% peak overload dampening. At $B = 8$, `VPI-SeverityFirst` is the sole policy eliminating **100% (2/2)** of chronic five-semester accreditation risks (`Kesehatan Masyarakat +6`, `Pendidikan Masyarakat +2`), whereas `DP-MaxCompliance`/`DP-MaxStudents` protect **64.4% (4,406)** of affected students. Embedding all four solvers inside an interactive BI decision pane empowers rectors to pick the policy matching current accreditation priorities.

---

## V. Discussion and Deployment Implications

Integrating MOCLAP solvers directly atop a Kimball Star Schema transforms passive BI scorecards into closed-loop prescriptive decision support systems [1], [2]. Because worst-case runtime across all 14 PTN-BLU institutions stays below **3.7 ms**, ministries and university senates can execute live budget simulations during annual `CPNS`/`PPPK` recruitment negotiations without specialized commercial optimization licenses.

Two practical extensions follow naturally from our benchmark design. First, our current integer model treats each lecturer hire as carrying identical unit payroll cost; incorporating heterogeneous recruitment costs (e.g., doctoral STEM specialist salaries versus general Master's lecturers) requires only substituting variable weight $w^{\text{cost}}_i$ in the 0-1 Knapsack capacity constraint while retaining exact dynamic programming optimality. Second, adding a hybrid $\epsilon$-constraint formulation that enforces mandatory clearance of chronic VPI = 1.00 units as hard constraints before running `DP-MaxStudents` on the remaining budget $B - \sum_{i: \text{VPI}_i=1} c_i$ merges accreditation risk immunity with maximum student impact.

---

## VI. Conclusion

This paper formulated the Multi-Objective Constrained Lecturer Allocation Problem (MOCLAP) and benchmarked exact dynamic programming and separable convex marginal solvers atop a dual-threshold Indonesian higher education BI warehouse. Across 41 active national PTN-BLU violations affecting 37,846 students, our exact solvers execute in under 3.7 ms and unlock massive efficiency gains under fiscal scarcity: allocating just 38.0% of the national deficit ($B = 100$ of 263 lecturers) clears 80.5% of violating programs (`DP-MaxCompliance`), lifts 69.9% of overloaded students into compliance (`DP-MaxStudents`), or reduces total relative statutory overload by 73.69% (`Convex-MinOverload`). By contrast, conventional single-threshold (`>1:45`) governance plateaus permanently at 29.3% compliance even under full funding. On UNSIL's longitudinal benchmark, combining VPI chronic-risk tracking with exact Pareto solvers equips academic executives with transparent, auditable recruitment schedules ready for direct integration into university BI dashboards.

---

## References

[1] K. Lepenioti, A. Bousdekis, D. Apostolou, and G. Mentzas, "Prescriptive analytics: Literature review and research challenges," *International Journal of Information Management*, vol. 50, pp. 57–70, 2020, doi: 10.1016/j.ijinfomgt.2019.04.003.

[2] D. Bertsimas and N. Kallus, "From predictive to prescriptive analytics," *Management Science*, vol. 66, no. 3, pp. 1025–1044, 2020, doi: 10.1287/mnsc.2018.3253.

[3] C. Wissuchek and P. Zschech, "Prescriptive analytics systems revised: A systematic literature review," *Information Systems and e-Business Management*, vol. 23, no. 2, pp. 279–353, 2025, doi: 10.1007/s10257-024-00688-w.

[4] Ministry of Research, Technology, and Higher Education of the Republic of Indonesia, *Regulation No. 2 of 2016 on Amendment to Regulation No. 26 of 2015 Concerning Educator Registration in Higher Education Institutions* (Permenristekdikti No. 2/2016), Jakarta, Indonesia, 2016.

[5] Ministry of Research, Technology, and Higher Education of the Republic of Indonesia, *Regulation No. 51 of 2018 on Establishment, Modification, Dissolution of Public Higher Education Institutions, and Licensing of Private Higher Education Institutions* (Permenristekdikti No. 51/2018), Jakarta, Indonesia, 2018.

[6] A. Stojanov and B. K. Daniel, "A decade of research into the application of big data and analytics in higher education: A systematic review of the literature," *Education and Information Technologies*, vol. 29, pp. 5807–5831, 2024, doi: 10.1007/s10639-023-12033-8.

[7] M. Correa-Peralta, J. Vinueza-Martínez, and L. Castillo-Heredia, "Evolution, topics and relevant research methodologies in business intelligence and data analysis in the academic management of higher education institutions: A literature review," *Results in Engineering*, vol. 25, Art. no. 103782, 2025, doi: 10.1016/j.rineng.2024.103782.

[8] R. Sequeira, A. Reis, P. Alves, and F. Branco, "Roadmap for implementing business intelligence systems in higher education institutions: Systematic literature review," *Information*, vol. 15, no. 4, Art. no. 208, 2024, doi: 10.3390/info15040208.

[9] H. M. Astuti, R. P. Wibowo, and A. Herdiyanti, "Towards the national higher education database in Indonesia: Challenges to data governance implementation from the perspective of a public university," *Procedia Computer Science*, vol. 234, pp. 1322–1331, 2024, doi: 10.1016/j.procs.2024.03.130.

[10] Q. Xu, "Study on educational decision support system integrating big data analysis and visualization," in *Proc. 3rd Int. Conf. Educational Knowledge and Informatization (EKI '25)*, Chongqing, China, Jul. 2025, pp. 500–505, doi: 10.1145/3765325.3765408.

[11] H. Chen, R. H. L. Chiang, and V. C. Storey, "Business intelligence and analytics: From big data to big impact," *MIS Quarterly*, vol. 36, no. 4, pp. 1165–1188, 2012, doi: 10.2307/41703503.

[12] R. Kimball and M. Ross, *The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling*, 3rd ed. Hoboken, NJ, USA: Wiley, 2013.

[13] H. Kellerer, U. Pferschy, and D. Pisinger, *Knapsack Problems*. Berlin, Germany: Springer, 2004, doi: 10.1007/978-3-540-24777-7_13.

[14] N. Katoh and T. Ibaraki, "Resource allocation problems," in *Handbook of Combinatorial Optimization*, D.-Z. Du and P. M. Pardalos, Eds. Boston, MA, USA: Springer, 1998, pp. 905–1006, doi: 10.1007/978-1-4613-0303-9_14.

[15] S. Chaudhuri, U. Dayal, and V. R. Narasayya, "An overview of business intelligence technology," *Communications of the ACM*, vol. 54, no. 8, pp. 88–98, 2011, doi: 10.1145/1978542.1978562.

[16] D. Bertsimas and B. P. G. Van Parys, "Bootstrap robust prescriptive analytics," *Mathematical Programming*, vol. 195, no. 1–2, pp. 39–78, 2022, doi: 10.1007/s10107-021-01679-2.

[17] K. Lepenioti, A. Bousdekis, D. Apostolou, and G. Mentzas, "Human-augmented prescriptive analytics with interactive multi-objective reinforcement learning," *IEEE Access*, vol. 9, pp. 100677–100693, 2021, doi: 10.1109/ACCESS.2021.3096662.

[18] B. Kawas, M. S. Squillante, D. Subramanian, and K. R. Varshney, "Prescriptive analytics for allocating sales teams to opportunities," in *Proc. 2013 IEEE 13th Int. Conf. Data Mining Workshops (ICDMW)*, 2013, pp. 211–218, doi: 10.1109/ICDMW.2013.156.

[19] M. Komarudin, Suharno, Mardiana, D. Despa, H. D. Septama, and T. Yulianti, "Design of key performance indicator dashboard for Indonesian higher education based on One Data," in *Proc. 2023 Int. Conf. Converging Technology in Electrical and Information Engineering (ICCTEIE)*, 2023, pp. 6–11, doi: 10.1109/ICCTEIE60099.2023.10366722.

[20] O.-C. Granmo, B. J. Oommen, S. A. Myrer, and M. G. Olsen, "Learning automata-based solutions to the nonlinear fractional knapsack problem with applications to optimal resource allocation," *IEEE Transactions on Systems, Man, and Cybernetics, Part B (Cybernetics)*, vol. 37, no. 1, pp. 166–175, 2007, doi: 10.1109/TSMCB.2006.879012.

[21] R. Zemach, "A state-space model for resource allocation in higher education," *IEEE Transactions on Systems Science and Cybernetics*, vol. 4, no. 2, pp. 108–118, 1968, doi: 10.1109/TSSC.1968.300137.

[22] S. Wu and M. Luo, "Selection and resource allocation strategies for chatbot technologies in higher education: An optimization model approach," *IEEE Access*, vol. 13, pp. 13156–13174, 2025, doi: 10.1109/ACCESS.2025.3530413.

[23] A. R. Hevner, S. T. March, J. Park, and S. Ram, "Design science in information systems research," *MIS Quarterly*, vol. 28, no. 1, pp. 75–105, 2004, doi: 10.2307/25148625.

[24] K. Peffers, T. Tuunanen, M. A. Rothenberger, and S. Chatterjee, "A design science research methodology for information systems research," *Journal of Management Information Systems*, vol. 24, no. 3, pp. 45–77, 2007, doi: 10.2753/MIS0742-1222240302.
