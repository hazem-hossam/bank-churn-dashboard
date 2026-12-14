# Credit Card Customer Churn & Retention Analytics

An end-to-end data cleaning, exploratory analysis, and dashboarding project built on the **BankChurners** dataset (**10,127** customers, **23** columns in the cleaned dataset after removing model-derived `Naive_Bayes_Classifier` columns and engineering `Utilization_Tier` and `Age_Group`).

## Dashboard Preview

![Executive Dashboard](BankChurners_dash.jpeg)

## Key Insights
- **Overall Churn Rate:** **16.07%** (**1,627** attrited customers vs. **8,500** existing customers).
- **Credit Utilization Driver:** Customers in the **0–5% (Inactive)** utilization tier experience a **32.5%** churn rate, compared to **6.2%** in the **50–75% (High)** tier.
- **Card Tier Contrast:** **Platinum** cardholders average **$9,000** in transaction spend (more than double **Blue** at **$4,225**), yet show a **25.0%** churn rate.
- **Activity & Engagement:** Churned customers show sharp drops in transaction count and spend, with risk rising alongside inactivity and contact frequency.

## Repository Contents
- `BankChurners_Cleaned-v2.csv`: Cleaned dataset ready for Power BI, Excel, or Python.
- `BankChurners_dash.jpeg`: Dashboard preview image.
- `Executive_Bank_Churn_Theme.json`: Custom Power BI theme (`#162238`, `#1E3A8A`, `#0D9488`, `#E11D48`, `#D97706`).
- `clean_and_prepare.py`: Python script for data cleaning and categorical binning.
- `dax_measures.dax`: DAX measures for core KPIs and churn/retention metrics.

## How to Use in Power BI
1. Open **Power BI Desktop** and import `BankChurners_Cleaned-v2.csv`.
2. Apply `Executive_Bank_Churn_Theme.json` via **View > Themes > Browse for themes**.
3. Add the DAX measures from `dax_measures.dax` and build the executive visuals.
