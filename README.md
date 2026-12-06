\# PesaPap Customer Growth, Engagement and Retention Analytics



\*\*PLP Academy – Data Analytics Capstone, Track B: Fintech and Mobile Money\*\*



\*\*Author:\*\* Alex Kinyua Kariuki



\## 1. Project Overview



This project analyses customer acquisition, onboarding, transaction behaviour, engagement and retention for a fictional mobile money platform called PesaPap.



The main business question is:



\*\*How can PesaPap improve customer activation, transaction engagement and long-term retention using data-driven growth strategies?\*\*



The PesaPap datasets are synthetic and do not represent actual company customers or transactions.



\## 2. Key Findings



\- 6,000 registered customers.

\- 5,996 customers completed at least one successful transaction.

\- 30-day activation rate: 65.33%.

\- Transaction success rate: 87.94%.

\- Successful transaction value: KES 48,412,318.09.

\- Send Money contributed 37.11% of successful transaction value.

\- Agent-acquired customers had the highest activation rate at 67.73%.

\- Digital Ads had the lowest activation rate among the main acquisition channels at 62.55%.

\- Average Month 1 cohort retention was 70.01% across 11 observable cohorts.



These findings describe the synthetic project dataset and should not be interpreted as actual PesaPap performance.



\## 3. Tools and Technologies



\- Python

\- Pandas and NumPy

\- Matplotlib and Seaborn

\- SciPy

\- SQLite and SQL

\- Jupyter Notebook

\- Excel



\## 4. Project Structure



```text

plp-capstone-b-alex-kariuki/

├── data/

│   ├── external/

│   ├── processed/

│   └── README.md

├── notebooks/

│   ├── 01\_cleaning.ipynb

│   ├── 02\_eda.ipynb

│   └── 03\_analysis.ipynb

├── src/

│   └── cleaning.py

├── sql/

│   └── queries.sql

├── reports/

│   ├── dashboard.png

│   ├── stakeholder\_summary.xlsx

│   ├── executive\_summary.md

│   ├── eda\_findings.csv

│   └── ...

├── requirements.txt

└── README.md

```



\## 5. Analysis Process



1\. Data loading and six-dimension data quality audit.

2\. Data cleaning, validation and documentation.

3\. Exporting cleaned datasets and loading them into SQLite.

4\. Exploratory data analysis and visualisation.

5\. SQL analysis using joins, aggregations, HAVING and window functions.

6\. Customer engagement and cohort retention analysis.

7\. Statistical testing of onboarding method and activation.

8\. Stakeholder reporting and recommendations.



\## 6. Dashboard and Reports



\- \[Project Dashboard](reports/dashboard.png)

\- \[Executive Summary](reports/executive\_summary.md)

\- \[Stakeholder Excel Workbook](reports/stakeholder\_summary.xlsx)



\## 7. How to Run



Clone the repository:



```bash

git clone https://github.com/Alkhan-019/plp-capstone-b-alex-kariuki.git

cd plp-capstone-b-alex-kariuki

```



Install dependencies:



```bash

pip install -r requirements.txt

```



Open the notebooks in Jupyter and run them in order:



1\. `01\_cleaning.ipynb`

2\. `02\_eda.ipynb`

3\. `03\_analysis.ipynb`



The notebooks use the project datasets and SQLite database.



\## 8. Data Privacy, Ethics and Limitations



The PesaPap customer and transaction records are synthetic. Customer identifiers are pseudonymous project identifiers. No real customer financial records are used.



External financial inclusion statistics come from the World Bank Global Findex 2025 edition and are analysed separately. They are not joined to individual synthetic customer records.



Results are descriptive of the generated dataset. Associations do not establish causation, and the synthetic data cannot establish actual business performance.



See `data/README.md` for source details, data dictionary, processing and privacy documentation.



\## 9. Author



\*\*Alex Kinyua Kariuki\*\*  

PLP Academy – Data Analytics Capstone  

Track B: Fintech and Mobile Money



