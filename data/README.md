
# Data Documentation

## 1. Project Data Overview

This project uses two separate data sources:

1. World Bank Global Findex Database 2025 country-level data.
2. A synthetic PesaPap customer, transaction and onboarding dataset generated specifically for this capstone.

The external dataset provides national financial inclusion context. The synthetic dataset supports customer engagement, transaction and retention analysis.

These datasets are not linked at individual level.

---

## 2. External Data: World Bank Global Findex 2025

**Publisher:** World Bank  
**Dataset:** Global Findex Database 2025  
**Geographic focus:** Kenya  
**Survey years:** 2011, 2014, 2017, 2021 and 2024  
**Access date:** 6 December 2026  
**Licence:** Creative Commons Attribution 4.0 International (CC BY 4.0)

**Official source:**  
https://www.worldbank.org/en/publication/globalfindex

### Files

| File | Description |
|---|---|
| `external/GlobalFindexDatabase2025.xlsx` | Original World Bank workbook |
| `processed/global_findex_kenya.csv` | Extracted Kenya country-level records |

### Selected Indicators

- Account ownership among adults.
- Financial institution account ownership.
- Mobile money account ownership.
- Borrowed any money.
- Adult population.
- Demographic categories such as gender, income, age, location, labour force and education.

The Kenya extract contains 55 records across five survey years.

Indicator values are represented as percentages in the processed CSV.

### Processing

The original workbook's `Data` sheet was loaded using pandas.

The descriptive header row was removed, and records with country code `KEN` were selected.

Relevant indicators were retained, data types were converted, and proportions were multiplied by 100 to produce percentages.

Missing values were preserved and were not replaced with zero.

---

## 3. Synthetic Data: PesaPap

**Source:** Original Python generator created for this project.  
**Generator:** `src/generate_data.py`  
**Random seed:** 77  
**Simulated transaction period:** January–December 2025.

### Files

| File | Description |
|---|---|
| `users.csv` | Synthetic customer profiles |
| `transactions.csv` | Synthetic transaction records |
| `onboarding.csv` | Synthetic customer onboarding records |
| `processed/users_clean.csv` | Cleaned customer records |
| `processed/transactions_clean.csv` | Cleaned transaction records |
| `processed/onboarding_clean.csv` | Cleaned onboarding records |
| `processed/cleaning_log.csv` | Data cleaning audit log |

### Data Dictionary

**Users**

- `customer_id`: Synthetic customer identifier.
- `signup_date`: Customer registration date.
- `county`: Simulated county.
- `acquisition_channel`: Simulated customer acquisition source.
- `customer_type`: Simulated customer category.

**Transactions**

- `transaction_id`: Synthetic transaction identifier.
- `customer_id`: Synthetic customer identifier.
- `transaction_date`: Transaction date.
- `product`: Simulated financial product.
- `amount_kes`: Transaction amount in Kenyan shillings.
- `transaction_status`: Simulated transaction outcome.
- `transaction_channel`: Simulated transaction channel.

**Onboarding**

- `customer_id`: Synthetic customer identifier.
- `onboarding_method`: Simulated onboarding method.
- `activation_30d`: Whether simulated activation occurred within 30 days.
- `onboarding_completion`: Simulated onboarding completion status.

---

## 4. Data Quality Issues

Controlled data quality issues were deliberately introduced into the synthetic data to support cleaning and audit exercises.

Examples include:

- Missing county values.
- Invalid acquisition categories.
- Duplicate transaction records.
- Missing customer references.
- Invalid transaction dates.
- Negative transaction amounts.
- Invalid product and onboarding categories.

The cleaning process is implemented in `src/cleaning.py`.

The cleaning log records the affected rows and operations performed.

---

## 5. Ethics and Privacy

The PesaPap dataset is entirely synthetic. It does not contain actual customer identities or real financial transactions.

No real customer names, telephone numbers, national identification numbers, account numbers, passwords or physical addresses are included.

Customer identifiers are generated for the simulation and do not identify real individuals.

The World Bank file used in this project contains country-level survey estimates and demographic aggregates. This project does not use respondent-level microdata.

No individual-level linkage is performed between the World Bank data and synthetic PesaPap customers.

Published tables and visualisations will use aggregate results and will not expose individual customer records.

---

## 6. Limitations

- Synthetic PesaPap behaviour may not represent real mobile money customers.
- World Bank indicators are survey estimates, not PesaPap operational metrics.
- The two datasets cover different populations and measurement periods.
- Missing World Bank indicators limit some comparisons.
- Results should be interpreted as an educational analytics exercise rather than actual business performance.

---

## 7. Attribution

World Bank. (2025). *The Global Findex Database 2025*. World Bank.

Source: https://www.worldbank.org/en/publication/globalfindex

Licensed under the Creative Commons Attribution 4.0 International licence (CC BY 4.0).
