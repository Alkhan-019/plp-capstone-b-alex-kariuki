-- PESAPAP CUSTOMER GROWTH, ENGAGEMENT AND RETENTION
-- SQL BUSINESS ANALYSIS QUERIES
-- Database: data/processed/pesapap.db

-- QUERY 1: Transaction status performance
SELECT
    transaction_status,
    COUNT(*) AS transaction_count,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM transactions), 2)
        AS percentage_share
FROM transactions
GROUP BY transaction_status
ORDER BY transaction_count DESC;


-- QUERY 2: Successful transaction performance by product
SELECT
    product,
    COUNT(*) AS successful_transactions,
    ROUND(SUM(amount_kes), 2) AS total_value_kes,
    ROUND(AVG(amount_kes), 2) AS average_transaction_kes
FROM transactions
WHERE transaction_status = 'Successful'
GROUP BY product
ORDER BY total_value_kes DESC;


-- QUERY 3: Customer type performance using JOIN
SELECT
    u.customer_type,
    COUNT(DISTINCT u.customer_id) AS active_customers,
    COUNT(t.transaction_id) AS successful_transactions,
    ROUND(SUM(t.amount_kes), 2) AS total_value_kes
FROM users AS u
INNER JOIN transactions AS t
    ON u.customer_id = t.customer_id
WHERE t.transaction_status = 'Successful'
GROUP BY u.customer_type
ORDER BY total_value_kes DESC;


-- QUERY 4: Acquisition channel activation using JOIN
SELECT
    u.acquisition_channel,
    COUNT(DISTINCT u.customer_id) AS registered_customers,
    SUM(o.activation_30d) AS activated_customers,
    ROUND(AVG(o.activation_30d) * 100, 2) AS activation_rate_pct
FROM users AS u
INNER JOIN onboarding AS o
    ON u.customer_id = o.customer_id
GROUP BY u.acquisition_channel
ORDER BY activation_rate_pct DESC;


-- QUERY 5: High-engagement customers using GROUP BY and HAVING
SELECT
    customer_id,
    COUNT(transaction_id) AS successful_transactions,
    ROUND(SUM(amount_kes), 2) AS total_value_kes
FROM transactions
WHERE transaction_status = 'Successful'
GROUP BY customer_id
HAVING COUNT(transaction_id) >= 10
ORDER BY successful_transactions DESC;


-- QUERY 6: Rank customers using a SQL window function
WITH customer_values AS (
    SELECT
        customer_id,
        COUNT(transaction_id) AS successful_transactions,
        SUM(amount_kes) AS total_value_kes
    FROM transactions
    WHERE transaction_status = 'Successful'
    GROUP BY customer_id
)
SELECT
    customer_id,
    successful_transactions,
    ROUND(total_value_kes, 2) AS total_value_kes,
    RANK() OVER (ORDER BY total_value_kes DESC) AS customer_value_rank
FROM customer_values
ORDER BY customer_value_rank
LIMIT 20;