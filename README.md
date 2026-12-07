# PesaPap Customer Growth, Engagement and Retention Analytics

**PLP Academy – Data Analytics Capstone, Track B: Fintech and Mobile Money**

**Author:** Alex Kinyua Kariuki

---

## 1. Project Overview

This project analyses customer acquisition, onboarding, transaction behaviour, engagement and retention for a fictional mobile money platform called **PesaPap**.

The central business question is:

> How can PesaPap improve customer activation, transaction engagement and long-term retention using data-driven growth strategies?

The project uses synthetic customer and transaction datasets. The findings do not represent actual PesaPap customers or financial performance.

## 2. Quick Access to Project Deliverables

The following links provide direct access to the main assessment components.

### A. Python notebooks

| Notebook | Purpose |
|---|---|
| [01 – Data Cleaning and Quality Audit](notebooks/01_cleaning.ipynb) | Six-dimension data-quality audit, reusable cleaning functions, cleaning log, cleaned dataset exports and SQLite loading |
| [02 – Exploratory Data Analysis](notebooks/02_eda.ipynb) | Data inspection, descriptive statistics, distributions, visualisations and exploratory findings |
| [03 – Advanced Analysis](notebooks/03_analysis.ipynb) | KPI scorecard, SQL analysis, customer engagement, cohort retention and statistical testing |

**Recommended execution order:** 01 → 02 → 03.

### B. Reusable code and database

- [Reusable cleaning module](src/cleaning.py)
- [SQL analytical queries](sql/queries.sql)
- [Processed SQLite database](data/processed/pesapap.db)
- [Data documentation and data dictionary](data/README.md)

### C. Stakeholder deliverables

| Deliverable | File |
|---|---|
| Executive summary | [executive_summary.md](reports/executive_summary.md) |
| Dashboard image | [dashboard.png](reports/dashboard.png) |
| Stakeholder Excel workbook | [stakeholder_summary.xlsx](reports/stakeholder_summary.xlsx) |
| Final presentation | [slides.pdf](reports/slides.pdf) |
| Monthly transaction visualisation | [monthly_transactions.png](reports/monthly_transactions.png) |
| Product performance visualisation | [product_performance.png](reports/product_performance.png) |

**Dashboard status:** The submitted dashboard is a static PNG visualisation. A published interactive Looker Studio, Power BI or Tableau dashboard is not currently included.

## 3. Key Business Findings

The analysis produced the following findings from the synthetic dataset:

| Metric | Result |
|---|---:|
| Registered customers | 6,000 |
| Active customers | 5,996 |
| 30-day activation rate | 65.33% |
| Total transactions | 49,964 |
| Successful transactions | 43,936 |
| Transaction success rate | 87.94% |
| Successful transaction value | KES 48,412,318.09 |
| Average successful transaction value | KES 1,101.88 |
| Average Month 1 retention | 70.01% |

Additional findings:

- Send Money contributed 37.11% of successful transaction value.
- Agent-acquired customers recorded the highest activation rate at 67.73%.
- Digital Ads recorded an activation rate of 62.55%.
- Month 1 retention was calculated across 11 observable cohorts.

These results are descriptive of the synthetic project data and should not be interpreted as actual company performance.

## 4. Statistical Analysis

A chi-square test of independence was conducted to examine the association between onboarding method and 30-day activation.

| Statistical measure | Result |
|---|---:|
| Chi-square statistic | 57.002 |
| Degrees of freedom | 2 |
| P-value | 4.19 × 10⁻¹³ |
| Cramér's V | 0.0975 |

The test indicates a statistically significant association, while Cramér's V indicates that the association is weak. This finding does not establish causation.

The December cohort was excluded from Month 1 retention calculations because it did not have a complete follow-up period.

See [03_analysis.ipynb](notebooks/03_analysis.ipynb) for the detailed analysis and interpretation.

## 5. Project Structure

```text
plp-capstone-b-alex-kariuki/
│
├── data/
│   ├── external/
│   ├── processed/
│   │   └── pesapap.db
│   └── README.md
│
├── notebooks/
│   ├── 01_cleaning.ipynb
│   ├── 02_eda.ipynb
│   └── 03_analysis.ipynb
│
├── src/
│   └── cleaning.py
│
├── sql/
│   └── queries.sql
│
├── reports/
│   ├── dashboard.png
│   ├── executive_summary.md
│   ├── stakeholder_summary.xlsx
│   ├── slides.pdf
│   ├── monthly_transactions.png
│   └── product_performance.png
│
├── create_stakeholder_report.py
├── requirements.txt
├── pyproject.toml
├── uv.lock
└── README.md
```

## 6. Tools and Technologies

- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- SciPy
- SQLite and SQL
- Jupyter Notebook
- Microsoft Excel
- Git and GitHub

## 7. Data Cleaning and Reproducibility

The cleaning pipeline is implemented in `src/cleaning.py` through the reusable `clean_dataset()` function.

The cleaning notebook:

1. Loads the source datasets.
2. Performs a six-dimension data-quality audit.
3. Cleans and validates the users, transactions and onboarding datasets.
4. Generates and saves the cleaning audit log.
5. Exports cleaned datasets.
6. Loads the cleaned datasets and cleaning log into SQLite.
7. Verifies the database tables and record counts.

The SQLite database contains:

- `users`
- `transactions`
- `onboarding`
- `cleaning_log`

The analysis notebooks use the prepared datasets and database to conduct exploratory and advanced analysis.

## 8. How to Run the Project

### Clone the repository

```bash
git clone https://github.com/Alkhan-019/plp-capstone-b-alex-kariuki.git

cd plp-capstone-b-alex-kariuki
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the notebooks

Open Jupyter Notebook or JupyterLab:

```bash
jupyter notebook
```

Run the notebooks in this order:

1. `notebooks/01_cleaning.ipynb`
2. `notebooks/02_eda.ipynb`
3. `notebooks/03_analysis.ipynb`

The first notebook prepares the cleaned datasets and SQLite database. The subsequent notebooks perform exploratory and advanced analysis.

## 9. Data Sources, Ethics and Limitations

The PesaPap customer, onboarding and transaction datasets are synthetic. They do not contain actual customer financial records.

External financial inclusion statistics from the World Bank Global Findex 2025 edition are used separately as contextual information and are not merged into individual synthetic customer records.

The project follows these principles:

- Transparent documentation of synthetic data.
- No use of real customer financial records.
- Clear distinction between synthetic findings and external context.
- Documentation of data-quality operations.
- Responsible interpretation of statistical associations.
- Recognition that synthetic results cannot establish actual business performance.

See [data/README.md](data/README.md) for dataset documentation, source details and processing information.

## 10. Author

**Alex Kinyua Kariuki**

PLP Academy – Data Analytics Capstone  
Track B: Fintech and Mobile Money

**GitHub:** [Alkhan-019](https://github.com/Alkhan-019)