# Customer Retention Analyzer

## Overview
This project identifies customer churn and retention patterns using Python and visualizes KPIs using Power BI.

## Steps to Run
1. Place your data in `data/customer_data.csv`.
2. Run the script:
   ```bash
   python scripts/retention_analyzer.py
   ```
3. Open Power BI → Load `outputs/retention_metrics.csv` and `outputs/churn_summary.csv`.
4. Create dashboards (Churn Rate by Gender, Active vs Churned, etc.).

## Requirements
- pandas
- numpy
