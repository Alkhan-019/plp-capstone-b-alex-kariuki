# PesaPap Customer Growth, Engagement and Retention Analytics

**Executive Summary**

**Prepared for:** Head of Growth and Customer Experience  
**Prepared by:** Alex Kinyua Kariuki  
**Project:** PLP Data Analytics Capstone – Track B: Fintech and Mobile Money  
**Analysis period:** January–December 2025

## 1. Business Problem

PesaPap seeks to understand customer acquisition, onboarding activation, transaction engagement and customer retention. The objective of this project is to identify opportunities to improve customer experience and strengthen ongoing platform engagement through data-driven analysis.

The analysis uses synthetic customer, transaction and onboarding records. It does not represent actual PesaPap customers or financial performance.

## 2. Key Findings

### Customer Acquisition and Activation
- 6,000 registered customers were analysed.
- Social Media was the largest acquisition channel, contributing 25.43% of registrations.
- Overall 30-day activation was 65.33%.
- Agent acquisition had the highest activation rate at 67.73%.
- Digital Ads had the lowest activation rate among valid channels at 62.55%.

### Transaction Performance
- 49,964 transactions were analysed.
- 43,936 transactions were successful, giving an 87.94% success rate.
- Total successful transaction value was KES 48,412,318.09.
- Average successful transaction value was KES 1,101.88.
- Failed and reversed transactions accounted for approximately 12.07% of recorded transactions.

### Product Performance
- Send Money contributed 37.11% of successful transaction value.
- Airtime contributed 29.54%.
- Bill Pay contributed 18.23%.
- Merchant Pay contributed 15.13%.

### Customer Engagement
- 5,996 customers completed at least one successful transaction.
- 1,196 customers completed at least 10 successful transactions.
- Individuals contributed 81.27% of successful transaction value.
- Small Businesses contributed 18.73%.

### Customer Retention
- Average Month 1 cohort retention was approximately 70.01% across 11 cohorts with an observed follow-up month.
- Retention estimates varied across signup cohorts.
- December's cohort has no subsequent month in the dataset and is therefore excluded from Month 1 retention.


## 3. Statistical Analysis

A chi-square test of independence was conducted to examine the relationship between onboarding method and 30-day customer activation.

The test produced the following results:

- Chi-square statistic: 57.002
- Degrees of freedom: 2
- P-value: 4.19 × 10⁻¹³
- Cramér's V: 0.0975

The results indicate a statistically significant association between onboarding method and 30-day activation (p < 0.05). However, the Cramér's V value indicates that the association is weak in magnitude.

This suggests that activation rates differ across onboarding methods, although onboarding method alone is unlikely to explain most differences in customer activation.

This is an observational analysis. Statistical association does not establish causation.

## 4. Recommendations

1. **Improve onboarding:** Investigate the agent onboarding experience and identify practices that could improve activation across other channels.
2. **Improve transaction reliability:** Investigate failed and reversed transactions to identify possible service and customer-experience improvements.
3. **Strengthen product engagement:** Prioritise customer engagement around Send Money and Airtime, which contribute the largest shares of successful transaction value.
4. **Develop customer segments:** Explore tailored engagement strategies for Small Businesses while maintaining Individual customer engagement.
5. **Encourage repeat usage:** Investigate the behaviours of high-engagement customers to inform responsible retention initiatives.
6. **Monitor retention:** Establish ongoing cohort monitoring using real operational data when available.

## 5. Expected Business Impact

Implementing these recommendations could help improve customer activation, transaction reliability, repeat usage and customer experience.

Actual business impact cannot be quantified from this synthetic dataset. Future measurement should use verified operational KPIs and controlled experiments where appropriate.

## 6. Tools and Technologies

- Python
- Pandas and NumPy
- SQLite and SQL
- Matplotlib and Seaborn
- SciPy
- Jupyter Notebook

## 7. Limitations

- PesaPap customer and transaction data are synthetic.
- The generated transaction pattern should not be interpreted as actual market growth or seasonality.
- Statistical associations do not prove causation.
- World Bank Global Findex country-level estimates are separate contextual indicators and were not joined to synthetic customer records.
- Real-world conclusions require validation using authorised operational data.

## 8. Conclusion

The project demonstrates an end-to-end fintech analytics workflow covering data quality, SQL analysis, exploratory data analysis, customer engagement, cohort retention, statistical testing and business recommendations.

The analysis provides a structured foundation for investigating customer growth and engagement opportunities, subject to validation with real business data.