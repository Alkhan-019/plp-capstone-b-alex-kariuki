
import sqlite3
import pandas as pd
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent
REPORTS_DIR = PROJECT_DIR / "reports"
DATABASE_PATH = PROJECT_DIR / "data" / "processed" / "pesapap.db"

REPORTS_DIR.mkdir(exist_ok=True)

conn = sqlite3.connect(DATABASE_PATH)

users = pd.read_sql_query("SELECT * FROM users", conn)
transactions = pd.read_sql_query("SELECT * FROM transactions", conn)
onboarding = pd.read_sql_query("SELECT * FROM onboarding", conn)

conn.close()

successful = transactions[
    transactions["transaction_status"] == "Successful"
].copy()

kpis = pd.DataFrame({
    "KPI": [
        "Registered Customers",
        "Active Customers",
        "30-Day Activation Rate (%)",
        "Total Transactions",
        "Successful Transactions",
        "Transaction Success Rate (%)",
        "Total Successful Value (KES)",
        "Average Transaction Value (KES)"
    ],
    "Value": [
        users["customer_id"].nunique(),
        successful["customer_id"].nunique(),
        round(onboarding["activation_30d"].mean() * 100, 2),
        len(transactions),
        len(successful),
        round(len(successful) / len(transactions) * 100, 2),
        round(successful["amount_kes"].sum(), 2),
        round(successful["amount_kes"].mean(), 2)
    ]
})

product_summary = (
    successful.groupby("product")
    .agg(
        transactions=("transaction_id", "count"),
        total_value_kes=("amount_kes", "sum"),
        average_value_kes=("amount_kes", "mean")
    )
    .reset_index()
)

product_summary[["total_value_kes", "average_value_kes"]] = (
    product_summary[["total_value_kes", "average_value_kes"]].round(2)
)

status_summary = (
    transactions.groupby("transaction_status")
    .size()
    .reset_index(name="transaction_count")
)

customer_summary = (
    successful.groupby("customer_id")
    .agg(
        successful_transactions=("transaction_id", "count"),
        total_value_kes=("amount_kes", "sum")
    )
    .reset_index()
)

customer_summary["total_value_kes"] = (
    customer_summary["total_value_kes"].round(2)
)

customer_summary = customer_summary.sort_values(
    "total_value_kes", ascending=False
)

output_file = REPORTS_DIR / "stakeholder_summary.xlsx"

with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
    kpis.to_excel(writer, sheet_name="KPI Scorecard", index=False)
    product_summary.to_excel(writer, sheet_name="Product Performance", index=False)
    status_summary.to_excel(writer, sheet_name="Transaction Status", index=False)
    customer_summary.to_excel(writer, sheet_name="Customer Summary", index=False)

    for worksheet in writer.book.worksheets:
        worksheet.freeze_panes = "A2"
        worksheet.auto_filter.ref = worksheet.dimensions

        for column_cells in worksheet.columns:
            max_length = max(
                len(str(cell.value or "")) for cell in column_cells
            )
            worksheet.column_dimensions[
                column_cells[0].column_letter
            ].width = min(max_length + 3, 35)

print("STAKEHOLDER WORKBOOK CREATED")
print(output_file)
print("EXISTS:", output_file.exists())
