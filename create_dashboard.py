
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE = Path(__file__).resolve().parent
DB = BASE / "data" / "processed" / "pesapap.db"
REPORTS = BASE / "reports"
REPORTS.mkdir(exist_ok=True)

conn = sqlite3.connect(DB)

users = pd.read_sql("SELECT * FROM users", conn)
transactions = pd.read_sql("SELECT * FROM transactions", conn)
onboarding = pd.read_sql("SELECT * FROM onboarding", conn)

conn.close()

successful = transactions[
    transactions["transaction_status"] == "Successful"
].copy()

# KPI calculations
registered = users["customer_id"].nunique()
active = successful["customer_id"].nunique()
success_rate = len(successful) / len(transactions) * 100
activation_rate = onboarding["activation_30d"].mean() * 100
total_value = successful["amount_kes"].sum()

# Prepare chart data
product = (
    successful.groupby("product")["amount_kes"]
    .sum().sort_values(ascending=True)
)

monthly = successful.copy()
monthly["month"] = pd.to_datetime(
    monthly["transaction_date"]
).dt.to_period("M").astype(str)

monthly = monthly.groupby("month").agg(
    transactions=("transaction_id", "count"),
    value=("amount_kes", "sum")
)

acquisition = onboarding.merge(
    users[["customer_id", "acquisition_channel"]],
    on="customer_id"
)

acquisition_summary = (
    acquisition.groupby("acquisition_channel")["activation_30d"]
    .mean().mul(100).sort_values()
)

status = transactions["transaction_status"].value_counts()

# Dashboard layout
fig, axes = plt.subplots(2, 2, figsize=(16, 10))
fig.suptitle(
    "PESAPAP | CUSTOMER GROWTH, ENGAGEMENT & RETENTION",
    fontsize=19, fontweight="bold"
)

# KPI cards
ax = axes[0, 0]
ax.axis("off")

kpis = [
    ("Registered Customers", f"{registered:,}"),
    ("Active Customers", f"{active:,}"),
    ("30-Day Activation", f"{activation_rate:.2f}%"),
    ("Transaction Success", f"{success_rate:.2f}%"),
    ("Successful Value", f"KES {total_value:,.0f}")
]

for i, (label, value) in enumerate(kpis):
    y = 0.88 - i * 0.19
    ax.text(0.05, y, label, fontsize=11, transform=ax.transAxes)
    ax.text(
        0.95, y, value, fontsize=13, fontweight="bold",
        ha="right", transform=ax.transAxes
    )

ax.set_title("KEY PERFORMANCE INDICATORS", fontweight="bold")

# Product performance
axes[0, 1].barh(product.index, product.values)
axes[0, 1].set_title("SUCCESSFUL VALUE BY PRODUCT")
axes[0, 1].set_xlabel("Transaction value (KES)")
axes[0, 1].ticklabel_format(axis="x", style="plain")

# Monthly activity
axes[1, 0].plot(
    monthly.index, monthly["transactions"], marker="o"
)
axes[1, 0].set_title("MONTHLY SUCCESSFUL TRANSACTIONS")
axes[1, 0].set_ylabel("Transactions")
axes[1, 0].tick_params(axis="x", rotation=45)

# Acquisition activation
axes[1, 1].barh(
    acquisition_summary.index, acquisition_summary.values
)
axes[1, 1].set_title("30-DAY ACTIVATION BY ACQUISITION CHANNEL")
axes[1, 1].set_xlabel("Activation rate (%)")

fig.text(
    0.5, 0.015,
    "Source: Synthetic PesaPap project dataset | Analysis period: 2025",
    ha="center", fontsize=9
)

plt.tight_layout(rect=[0, 0.04, 1, 0.94])

output = REPORTS / "dashboard.png"
plt.savefig(output, dpi=200, bbox_inches="tight")
plt.close()

print("DASHBOARD CREATED")
print(output)
print("EXISTS:", output.exists())
