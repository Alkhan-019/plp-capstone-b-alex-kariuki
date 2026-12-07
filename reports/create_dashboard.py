
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from pathlib import Path

# ============================================================
# 1. PROJECT PATHS
# ============================================================

BASE = Path(__file__).resolve().parent.parent

DB = BASE / "data" / "processed" / "pesapap.db"
REPORTS = BASE / "reports"

REPORTS.mkdir(parents=True, exist_ok=True)

COHORT_FILE = REPORTS / "cohort_retention.csv"

# ============================================================
# 2. LOAD DATA
# ============================================================

if not DB.exists():
    raise FileNotFoundError(f"Database not found: {DB}")

if not COHORT_FILE.exists():
    raise FileNotFoundError(f"Cohort file not found: {COHORT_FILE}")

conn = sqlite3.connect(DB)

try:
    users = pd.read_sql_query("SELECT * FROM users", conn)
    transactions = pd.read_sql_query("SELECT * FROM transactions", conn)
    onboarding = pd.read_sql_query("SELECT * FROM onboarding", conn)
finally:
    conn.close()

cohort_retention = pd.read_csv(COHORT_FILE)

# ============================================================
# 3. PREPARE DATA
# ============================================================

successful = transactions[
    transactions["transaction_status"] == "Successful"
].copy()

registered = users["customer_id"].nunique()
active = successful["customer_id"].nunique()

total_transactions = len(transactions)
successful_count = len(successful)

success_rate = (
    successful_count / total_transactions * 100
    if total_transactions else 0
)

activation_rate = onboarding["activation_30d"].mean() * 100

total_value = successful["amount_kes"].sum()

# Month 1 retention: period_number = 1
cohort_retention["period_number"] = pd.to_numeric(
    cohort_retention["period_number"],
    errors="coerce"
)

month1_data = cohort_retention[
    cohort_retention["period_number"] == 1
]

if month1_data.empty:
    raise ValueError("No Month 1 cohort retention records found.")

month1_retention = month1_data["retention_pct"].mean()

# ============================================================
# 4. PRODUCT PERFORMANCE
# ============================================================

product = (
    successful
    .groupby("product")["amount_kes"]
    .sum()
    .sort_values(ascending=True)
)

# Exclude unknown categories from comparison
product = product[
    ~product.index.astype(str).str.strip().str.lower().isin(
        ["unknown", "unknown product", "nan", ""]
    )
]

# ============================================================
# 5. MONTHLY TRANSACTION ACTIVITY
# ============================================================

monthly = successful.copy()

monthly["month"] = pd.to_datetime(
    monthly["transaction_date"],
    errors="coerce"
).dt.to_period("M").astype(str)

monthly = (
    monthly.groupby("month")
    .agg(
        transactions=("transaction_id", "count"),
        value=("amount_kes", "sum")
    )
    .sort_index()
)

# ============================================================
# 6. ACQUISITION CHANNEL PERFORMANCE
# ============================================================

acquisition = onboarding.merge(
    users[["customer_id", "acquisition_channel"]],
    on="customer_id",
    how="inner"
)

acquisition_summary = (
    acquisition
    .groupby("acquisition_channel")["activation_30d"]
    .mean()
    .mul(100)
    .sort_values()
)

acquisition_summary = acquisition_summary[
    ~acquisition_summary.index.astype(str).str.strip().str.lower().isin(
        ["unknown", "nan", ""]
    )
]

# ============================================================
# 7. KPI SCORECARD
# ============================================================

kpis = [
    ("REGISTERED CUSTOMERS", f"{registered:,}"),
    ("ACTIVE CUSTOMERS", f"{active:,}"),
    ("TOTAL TRANSACTIONS", f"{total_transactions:,}"),
    ("TRANSACTION SUCCESS", f"{success_rate:.2f}%"),
    ("30-DAY ACTIVATION", f"{activation_rate:.2f}%"),
    ("MONTH 1 RETENTION", f"{month1_retention:.2f}%"),
    ("SUCCESSFUL VALUE", f"KES {total_value:,.0f}")
]

# ============================================================
# 8. DASHBOARD DESIGN
# ============================================================

fig = plt.figure(figsize=(20, 12))

fig.suptitle(
    "PESAPAP | CUSTOMER GROWTH, ENGAGEMENT & RETENTION",
    fontsize=20,
    fontweight="bold",
    y=0.98
)

# KPI cards across the top
for i, (label, value) in enumerate(kpis):

    ax = fig.add_axes([
        0.025 + i * 0.139,
        0.81,
        0.125,
        0.105
    ])

    ax.axis("off")

    card = FancyBboxPatch(
        (0, 0),
        1,
        1,
        boxstyle="round,pad=0.025",
        facecolor="#EAF2F8",
        edgecolor="#B4C7D9",
        linewidth=1.2,
        transform=ax.transAxes
    )

    ax.add_patch(card)

    ax.text(
        0.5,
        0.68,
        label,
        ha="center",
        va="center",
        fontsize=9,
        fontweight="bold",
        color="#34495E",
        transform=ax.transAxes
    )

    ax.text(
        0.5,
        0.32,
        value,
        ha="center",
        va="center",
        fontsize=13,
        fontweight="bold",
        color="#154360",
        transform=ax.transAxes
    )

# Four analytical charts
axes = [
    fig.add_axes([0.08, 0.49, 0.38, 0.23]),
    fig.add_axes([0.56, 0.49, 0.38, 0.23]),
    fig.add_axes([0.08, 0.15, 0.38, 0.23]),
    fig.add_axes([0.56, 0.15, 0.38, 0.23])
]

# ============================================================
# 9. PRODUCT PERFORMANCE
# ============================================================

ax = axes[0]

bars = ax.barh(
    product.index,
    product.values,
    color="#2874A6"
)

ax.set_title(
    "SUCCESSFUL TRANSACTION VALUE BY PRODUCT",
    fontweight="bold"
)

ax.set_xlabel("Transaction value (KES)")
ax.ticklabel_format(axis="x", style="plain")
ax.grid(axis="x", alpha=0.2)

for bar in bars:
    width = bar.get_width()
    ax.text(
        width,
        bar.get_y() + bar.get_height() / 2,
        f"  {width / 1_000_000:.2f}M",
        va="center",
        fontsize=9
    )

# ============================================================
# 10. MONTHLY TRANSACTION ACTIVITY
# ============================================================

ax = axes[1]

ax.plot(
    monthly.index,
    monthly["transactions"],
    marker="o",
    linewidth=2,
    color="#148F77"
)

ax.set_title(
    "MONTHLY SUCCESSFUL TRANSACTIONS",
    fontweight="bold"
)

ax.set_ylabel("Successful transactions")
ax.tick_params(axis="x", rotation=45)
ax.grid(alpha=0.25)

# ============================================================
# 11. ACQUISITION CHANNEL ACTIVATION
# ============================================================

ax = axes[2]

bars = ax.barh(
    acquisition_summary.index,
    acquisition_summary.values,
    color="#8E44AD"
)

ax.set_title(
    "30-DAY ACTIVATION BY ACQUISITION CHANNEL",
    fontweight="bold"
)

ax.set_xlabel("Activation rate (%)")
ax.grid(axis="x", alpha=0.2)

for bar in bars:
    width = bar.get_width()
    ax.text(
        width,
        bar.get_y() + bar.get_height() / 2,
        f"  {width:.2f}%",
        va="center",
        fontsize=9
    )

# ============================================================
# 12. TRANSACTION STATUS
# ============================================================

ax = axes[3]

status = transactions["transaction_status"].value_counts()

bars = ax.bar(
    status.index,
    status.values,
    color=["#2874A6", "#E67E22", "#C0392B"][:len(status)]
)

ax.set_title(
    "TRANSACTION STATUS DISTRIBUTION",
    fontweight="bold"
)

ax.set_ylabel("Number of transactions")
ax.grid(axis="y", alpha=0.2)

for bar in bars:
    height = bar.get_height()
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        height,
        f"{height:,.0f}",
        ha="center",
        va="bottom",
        fontsize=9
    )

# ============================================================
# 13. SOURCE AND EXPORT
# ============================================================

fig.text(
    0.5,
    0.04,
    "Source: Synthetic PesaPap project dataset | Analysis period: 2025",
    ha="center",
    fontsize=10,
    color="#566573"
)

fig.text(
    0.5,
    0.015,
    "Illustrative analysis only — not actual PesaPap operational performance.",
    ha="center",
    fontsize=9,
    color="#7B241C"
)

output = REPORTS / "dashboard.png"

plt.savefig(
    output,
    dpi=300,
    bbox_inches="tight"
)

plt.close()

# ============================================================
# 14. VERIFICATION
# ============================================================

print("=" * 60)
print("PESAPAP STAKEHOLDER DASHBOARD CREATED")
print("=" * 60)

print(f"Registered customers: {registered:,}")
print(f"Active customers: {active:,}")
print(f"Total transactions: {total_transactions:,}")
print(f"Transaction success rate: {success_rate:.2f}%")
print(f"30-day activation: {activation_rate:.2f}%")
print(f"Month 1 retention: {month1_retention:.2f}%")
print(f"Successful transaction value: KES {total_value:,.2f}")

print("\nDASHBOARD FILE:")
print(output)
print("FILE EXISTS:", output.exists())
print("FILE SIZE:", output.stat().st_size, "bytes")
