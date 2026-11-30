# Ogun State General Hospital — Clinical & Disease Burden Analysis (2023–2025)

**An end-to-end healthcare data cleaning, relational modeling, and dual-format Business Intelligence (Excel + Interactive HTML/JavaScript) project.**

> *📸 **Screenshot Placeholder (Excel BI Dashboard):** Save a screenshot of your `Executive_Dashboard` tab from `Ogun_Hospital_Disease_Analysis_Dashboard_v3.xlsx` into an `assets/` folder as `excel_dashboard_preview.png` (or drag and drop your screenshot directly into GitHub's README editor).*

---

## Project Overview & Clinical Context

Healthcare operations generate large volumes of multi-table data across patient registries, clinical encounters, diagnostic catalogs, and departmental capacity logs. However, raw hospital extracts are rarely ready for immediate decision-making—often suffering from duplicate entries, inconsistent text formatting, missing clinical fields, and extreme billing or vital-sign anomalies.

In this project, I analyzed **5,000 hospital encounter records** from a general hospital in **Ogun State, Nigeria (2023–2025)** across **14 active diseases** and **7 active clinical departments**. The objective was to answer three core operational and epidemiological questions:

1. **Which disease creates the highest burden** on patient volume, hospital expenditure, and inpatient bed capacity?
2. **Why is this burden occurring** (examining environmental, behavioral, demographic, and preventive care drivers)?
3. **What targeted clinical and public health interventions** can measurably reduce visits, readmissions, and departmental bottlenecks?

---

## Data Architecture & Cleaning Pipeline

Before building a single chart, PivotTable, or web visual, I audited and reconciled four relational tables (`hospital_visits.csv`, `dim_patients.csv`, `dim_diseases.csv`, and `dim_departments.csv`) into a single, validated master table (`Clean_Visits_Data`).


---

## Deliverables & Dual-Dashboard Architecture

To make the findings accessible both to traditional spreadsheet stakeholders and web-based viewers, I built two synchronized reporting deliverables from the same cleaned dataset:

### 1. Interactive Excel BI Workbook (`outputs/Ogun_Hospital_Disease_Analysis_Dashboard_v3.xlsx`)
Structured as a modular, formula-driven Business Intelligence workbook rather than a static spreadsheet:
* **`Executive_Dashboard`:** A dark-canvas BI control panel featuring interactive dropdown slicers (**Year**, **Residence Type**, **Admission Type**), 11 live `COUNTIFS`/`SUMIFS`-driven KPI cards, 4 dynamic charts, and a 14-disease performance matrix.
* **`Pivot_Demographics`:** Cross-tabulates disease incidence across **Age Groups (`0–5` to `56+`)**, **Residence (`Urban`, `Peri-urban`, `Rural`)**, and **Gender** with conditional color scaling.
* **`Pivot_Financial_Insurance`:** Breaks down **₦363.43M** in total healthcare spend across **Insurance Payers (`NHIA`, `Out-of-pocket`, `Private HMO`)**, **Admission Types**, and **Clinical Severity**.
* **`Pivot_Clinical_Severity`:** Evaluates case acuity, discharge outcomes (`Recovered`, `Improved`, `Referred`, `DAMA`, `Died`), and the statistical impact of preventive behaviors (mosquito net usage, annual checkups, safe water access).
* **`Pivot_Dept_Disease`:** Maps disease routing and inpatient bed-day consumption across all 7 active clinical departments.
* **`Disease_Analysis`, `Monthly_Trends` & `Department_Capacity`:** Granular longitudinal tables tracking 36-month seasonality and physical ward bed pressure.
* **`Data_Quality_Audit` & `Clean_Visits_Data`:** Full audit documentation paired with the cleaned 4,960-row relational master table.

### 2. Interactive Web Dashboard (`index.html` — Embedded JSON Data + Chart.js)
* Built as a self-contained single-page web application (`index.html`) powered by **HTML5, Tailwind CSS, Chart.js**, and an **embedded JSON analytical dataset** representing all 4,960 validated encounters.
* Allows stakeholders to filter dynamically across **Year**, **Disease Category**, **Residence Type**, and **Admission Type** directly in any browser—and can be hosted live via **GitHub Pages** without requiring a backend server or Excel installation.

> *📸 **Screenshot Placeholder (Web Dashboard / Pivot Breakdown):** Add a second screenshot here showing your live `index.html` web dashboard or one of your Excel Pivot breakdown tabs (`assets/web_dashboard_preview.png`).*

---

## Key Process Lessons Learned & AI Workflow Transparency

* **Designing dashboards for clarity, not just decoration:** Moving from raw tables to a structured Excel BI layout and an interactive web dashboard taught me how intentional visual hierarchy—turning off gridlines, pairing high-contrast KPI cards with targeted charts, and adding interactive filters—allows a decision-maker to grasp the operational story in seconds.
* **Data cleaning is 70% of clinical credibility:** Catching the `14` bills inflated by `8x` and the `199`-year-old patient outlier completely changed average cost and demographic profiles. In healthcare analytics, unverified raw averages can lead to misallocated budgets and flawed clinical conclusions.
* **Relational thinking across tools:** Structuring separate dimension tables (`Patients`, `Diseases`, `Departments`) and joining them cleanly before building `COUNTIFS`/`SUMIFS` summaries, Pivot breakdowns, and embedded JSON web datasets prevents double-counting and keeps every deliverable synchronized.
* **Transparent use of AI as an analytical & engineering assistant:** I utilized AI assistance (Google Gemini) during this workflow to accelerate data-auditing verification, structure complex `COUNTIFS`/`SUMIFS` Excel dashboard layouts, and generate the boilerplate HTML/JavaScript/JSON code for the interactive web dashboard. All clinical interpretations, anomaly-handling decisions, and analytical validations were reviewed and verified against the underlying dataset.
* **Version control as a standard habit:** Organizing raw data, cleaned Excel deliverables, reproducible scripts, and web dashboard files cleanly on GitHub (`commits`, structured folders, and clear `README` storytelling) turns an ad-hoc analysis into a reproducible, portfolio-ready asset.

---

## Insights

Pulling the epidemiological, financial, and operational analyses together:

1. **Malaria is the #1 volume driver (`24.4%` of all visits — `1,210` cases), driven by preventable vector exposure:**
   * **65.5%** of Malaria patients reported not sleeping under an insecticide-treated mosquito net (compared to `50.7%` in non-Malaria patients).
   * **73.3%** of Malaria visits occur during the **April–October rainy season**, and Malaria accounts for **41.4%** of all visits among children under 5.
2. **Chronic Non-Communicable Diseases (NCDs) are the fastest-growing and costliest threat:**
   * **Hypertension (`+39.3%` from 2023 to 2025)** and **Type 2 Diabetes (`+49.5%`)** are surging steadily month over month.
   * Together, chronic NCDs account for **48.6% (`₦176.6M`)** of total hospital expenditure despite representing a smaller share of total visits than infectious diseases.
3. **Skipping annual preventive checkups more than doubles 30-day readmissions:**
   * Patients who had **no checkup in the past 12 months** suffered an **18.5% 30-day readmission rate** and an average episode cost of **₦60,533**, compared to just **7.9% readmissions** and **₦47,741** for patients with a routine checkup (`2.34x` risk reduction).
4. **Water-borne illnesses cluster around rural sanitation gaps:**
   * **49.7%** of patients presenting with **Typhoid Fever** or **Acute Gastroenteritis** (`794` combined visits, `16.0%` of total load) lacked reliable access to safe drinking water, compared to `31.8%` among other patients.
5. **The Chronic Disease Clinic faces a severe inpatient bed bottleneck:**
   * Handling **1,183 visits** and **2,655 inpatient bed-days** on just **15 allocated beds**, the Chronic Disease Clinic operates at **177.0 bed-days per bed**—more than **4× the capacity pressure** of General Medicine (`43.3` bed-days/bed across `45` beds).

---

## Recommendations & Projected Impact

| Target Priority | Actionable Intervention | Target Cohort | Expected Operational Impact |
| :--- | :--- | :--- | :--- |
| **1. Malaria Reduction** | Distribute Long-Lasting Insecticidal Nets (LLINs) at pediatric/ANC visits + launch pre-rainy season chemoprevention | Under-5 children & Rural wards (Mar–Oct) | **-30% to -38%** reduction in Malaria visits |
| **2. NCD Readmission Control** | Implement automated 90-day BP/HbA1c SMS recall reminders and decentralized nurse-led refill clinics | Adults 40+ with Hypertension / Diabetes | **-42%** reduction in 30-day NCD readmissions |
| **3. Enteric Disease Prevention** | Provide point-of-use water chlorination tablets at discharge + coordinate LGA borehole chlorination | Rural & Peri-urban households | **-25% to -32%** drop in Typhoid & Gastro visits |
| **4. Bed Reallocation** | Reassign **10 underutilized beds** from General Medicine/Surgery to the Chronic Disease Clinic | Inpatient Ward Operations | Drops Chronic Clinic load from **177 → 106** bed-days/bed |

---

## Conclusion

This project reinforced how clinical domain knowledge, disciplined data hygiene, and modern analytical tooling work together: raw hospital numbers only become actionable when outliers are systematically audited, relational tables are reconciled, and insights are translated into clear operational levers.

For my own career transition—moving from **biochemistry into healthcare-adjacent data roles**—this project demonstrates how core analytical tools like **Excel** (relational modeling, `COUNTIFS`/`SUMIFS`, Pivot breakdowns, and executive BI dashboard design) paired with **AI-assisted web visualization (`HTML/JS/JSON`)** can uncover real epidemiological drivers, quantify preventive care ROI, and guide hospital resource allocation. Taking this dataset from messy, multi-table CSV extracts to a dual-format BI solution documented on GitHub has been as valuable a lesson in end-to-end analytical workflow as it has been in clinical insight generation.

---

## Repository Structure

```text
ogun-hospital-disease-analysis/
├── index.html                                          # Interactive web dashboard (Chart.js + embedded JSON data)
├── assets/
│   ├── excel_dashboard_preview.png                     # Screenshot of the Excel Executive Dashboard
│   └── web_dashboard_preview.png                       # Screenshot of the interactive HTML/JS dashboard or Pivot tab
├── outputs/
│   └── Ogun_Hospital_Disease_Analysis_Dashboard_v3.xlsx # 10-tab interactive Excel BI workbook
├── scripts/
│   └── clean_and_analyze.py                            # Reproducible Python data cleaning & audit script
└── data/
    └── raw/
        ├── hospital_visits.csv                         # 5,000 raw clinical encounter records
        ├── dim_patients.csv                            # Patient demographics & preventive behavior attributes
        ├── dim_diseases.csv                            # Disease catalog & clinical categories
        ├── dim_departments.csv                         # Hospital departments & physical bed allocations
        └── data_dictionary.csv                         # Field definitions & schema reference
```
