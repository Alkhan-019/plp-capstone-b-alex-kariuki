
"""
PesaPap Synthetic Data Generator
Assignment 6A – Track B: Fintech and Mobile Money

Generates reproducible synthetic customer, transaction,
and onboarding datasets for analytics and data-quality auditing.
"""

from pathlib import Path

import numpy as np
import pandas as pd


# --------------------------------------------------
# 1. PROJECT CONFIGURATION
# --------------------------------------------------

SEED = 77
N_USERS = 6_000
N_TRANSACTIONS = 50_000

START_DATE = pd.Timestamp("2025-01-01")
END_DATE = pd.Timestamp("2025-12-31")

rng = np.random.default_rng(SEED)

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)


# --------------------------------------------------
# 2. GENERATE USERS
# --------------------------------------------------

user_ids = [f"PP{number:06d}" for number in range(1, N_USERS + 1)]

signup_dates = START_DATE + pd.to_timedelta(
    rng.integers(
        0,
        (END_DATE - START_DATE).days + 1,
        size=N_USERS
    ),
    unit="D"
)

users = pd.DataFrame({
    "customer_id": user_ids,
    "signup_date": signup_dates,
    "county": rng.choice(
        [
            "Nairobi", "Kiambu", "Mombasa", "Nakuru",
            "Machakos", "Kisumu", "Uasin Gishu",
            "Kakamega", "Meru", "Kajiado"
        ],
        size=N_USERS
    ),
    "acquisition_channel": rng.choice(
        ["Social Media", "Referral", "Agent", "Digital Ads", "Branch"],
        size=N_USERS,
        p=[0.25, 0.22, 0.20, 0.18, 0.15]
    ),
    "customer_type": rng.choice(
        ["Individual", "Small Business"],
        size=N_USERS,
        p=[0.82, 0.18]
    )
})


# --------------------------------------------------
# 3. GENERATE TRANSACTIONS
# --------------------------------------------------

selected_users = rng.integers(0, N_USERS, size=N_TRANSACTIONS)

transaction_customers = users.iloc[selected_users].reset_index(drop=True)

signup_days = (
    transaction_customers["signup_date"] - START_DATE
).dt.days.to_numpy()

remaining_days = (END_DATE - START_DATE).days - signup_days

random_offsets = np.array([
    rng.integers(0, days + 1)
    for days in remaining_days
])

transaction_dates = (
    transaction_customers["signup_date"].reset_index(drop=True)
    + pd.to_timedelta(random_offsets, unit="D")
)

transactions = pd.DataFrame({
    "transaction_id": [
        f"TX{number:07d}"
        for number in range(1, N_TRANSACTIONS + 1)
    ],
    "customer_id": transaction_customers["customer_id"],
    "transaction_date": transaction_dates,
    "product": rng.choice(
        ["Airtime", "Bill Pay", "Send Money", "Merchant Pay"],
        size=N_TRANSACTIONS,
        p=[0.30, 0.18, 0.37, 0.15]
    ),
    "amount_kes": np.round(
        rng.lognormal(mean=6.5, sigma=1.0, size=N_TRANSACTIONS),
        2
    ),
    "transaction_status": rng.choice(
        ["Successful", "Failed", "Reversed"],
        size=N_TRANSACTIONS,
        p=[0.88, 0.08, 0.04]
    ),
    "transaction_channel": rng.choice(
        ["App", "USSD", "Agent"],
        size=N_TRANSACTIONS,
        p=[0.50, 0.35, 0.15]
    )
})


# --------------------------------------------------
# 4. GENERATE ONBOARDING DATA
# --------------------------------------------------

onboarding_method = rng.choice(
    ["Assisted", "Self-service"],
    size=N_USERS,
    p=[0.35, 0.65]
)

activation_probabilities = np.where(
    onboarding_method == "Assisted",
    0.72,
    0.62
)

activation_30d = (
    rng.random(N_USERS) < activation_probabilities
)

onboarding = pd.DataFrame({
    "customer_id": user_ids,
    "onboarding_method": onboarding_method,
    "activation_30d": activation_30d,
    "onboarding_completion": rng.choice(
        ["Completed", "Incomplete"],
        size=N_USERS,
        p=[0.91, 0.09]
    )
})


# --------------------------------------------------
# 5. INTRODUCE CONTROLLED DATA-QUALITY ISSUES
# --------------------------------------------------

# Users: missing county values
users.loc[
    rng.choice(users.index, size=30, replace=False),
    "county"
] = np.nan

# Users: invalid acquisition category
users.loc[0, "acquisition_channel"] = "Unknown Channel"

# Transactions: duplicate records
duplicate_rows = transactions.sample(
    n=25,
    random_state=SEED
)

transactions = pd.concat(
    [transactions, duplicate_rows],
    ignore_index=True
)

# Transactions: missing customer identifiers
missing_customer_rows = rng.choice(
    transactions.index,
    size=20,
    replace=False
)

transactions.loc[
    missing_customer_rows,
    "customer_id"
] = np.nan

# Transactions: negative amounts
negative_rows = rng.choice(
    transactions.index,
    size=15,
    replace=False
)

transactions.loc[
    negative_rows,
    "amount_kes"
] = -abs(transactions.loc[negative_rows, "amount_kes"])

# Transactions: invalid product category
transactions.loc[1, "product"] = "Other Product"

# Transactions: missing transaction status
transactions.loc[2, "transaction_status"] = np.nan

# Transactions: invalid date
transactions["transaction_date"] = (
    transactions["transaction_date"].astype(object)
)

transactions.loc[3, "transaction_date"] = "not-a-date"

# Onboarding: missing method
onboarding.loc[10, "onboarding_method"] = np.nan

# Onboarding: invalid completion category
onboarding.loc[11, "onboarding_completion"] = "Pending Review"


# --------------------------------------------------
# 6. SAVE RAW DATASETS
# --------------------------------------------------

users.to_csv(DATA_DIR / "users.csv", index=False)

transactions.to_csv(
    DATA_DIR / "transactions.csv",
    index=False
)

onboarding.to_csv(
    DATA_DIR / "onboarding.csv",
    index=False
)


# --------------------------------------------------
# 7. DISPLAY GENERATION SUMMARY
# --------------------------------------------------

print("=" * 55)
print("PESAPAP SYNTHETIC DATA GENERATION COMPLETE")
print("=" * 55)

print(f"Users: {len(users):,}")
print(f"Transactions: {len(transactions):,}")
print(f"Onboarding records: {len(onboarding):,}")

print("\nDATE COVERAGE")
print(f"Start: {START_DATE.date()}")
print(f"End:   {END_DATE.date()}")

print("\nFILES SAVED")

for filename in [
    "users.csv",
    "transactions.csv",
    "onboarding.csv"
]:
    print(f"data/{filename}")

print("\nRandom seed:", SEED)
print("=" * 55)
