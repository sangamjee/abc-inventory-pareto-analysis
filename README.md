# Inventory Classification & ABC Pareto Analysis

An end-to-end **MIS Reporting, Data Quality Audit, and Inventory Segmentation** project built in **MS Excel** and **Python (Pandas, Matplotlib)**. It identifies high-impact SKUs driving the majority of annual inventory value and establishes structured control policies to optimize working capital.

![ABC Pareto Curve](pareto_curve.png)

---

## Business Problem
Retail and distribution operations often track hundreds of SKUs with identical replenishment rules, leading to stockouts on high-revenue items and excess cash tied up in slow-moving inventory. Additionally, raw ERP exports routinely contain duplicate SKU entries, negative stock balances, and unit-cost data-entry spikes that distort MIS reports if left unaudited.

## Key Findings & Results
* **Total Portfolio Evaluated:** 150 active SKUs representing **₹4,529,320** in annual usage value.
* **Data Exceptions Audited:** Flagged and remediated **4 raw data anomalies** prior to reporting (**2 duplicate SKU records**, **1 negative stock balance**, and **1 extreme unit-cost outlier**).
* **Pareto Concentration:** Just **44 Class A SKUs (29.3% of catalog)** drive **79.8% of total annual value** (₹3,615,046).

| ABC Class | SKU Count | % of SKUs | Annual Usage Value (₹) | % of Total Value | Recommended Control Policy |
| :---: | :---: | :---: | :---: | :---: | :--- |
| **A** | 44 | 29.3% | ₹3,615,046 | 79.8% | Tight safety stock, weekly cycle counts, direct vendor SLA reviews |
| **B** | 50 | 33.3% | ₹685,720 | 15.1% | Automated reorder triggers, monthly review, balanced buffer stock |
| **C** | 56 | 37.3% | ₹228,554 | 5.0% | Bulk ordering, quarterly review, discount clearance for slow movers |
| **Total** | **150** | **100.0%** | **₹4,529,320** | **100.0%** | **100% Portfolio Coverage** |

---

## Repository Contents
* `ABC_Inventory_Dashboard.xlsx` — Formula-driven 3-tab Excel workbook (`Executive_Summary`, `ABC_Calculation`, `Raw_Data`) featuring `COUNTIFS`/`SUMIF` KPI cards, dynamic Pareto formulas, conditional formatting, data audit flags, and an embedded summary chart.
* `abc_analysis.py` — Automated Python pipeline reproducing data cleaning, ABC segmentation, and dual-axis Pareto chart export.
* `inventory_raw.csv` — Raw 152-row SKU dataset with embedded data quality anomalies for validation testing.
* `pareto_curve.png` — Dual-axis Pareto visualization highlighting 80% (Class A) and 95% (Class B) cutoffs.

## How to Run
```bash
pip install pandas numpy matplotlib
python abc_analysis.py
```
