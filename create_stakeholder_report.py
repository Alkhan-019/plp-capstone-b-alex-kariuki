
import sqlite3
import pandas as pd

from pathlib import Path
from openpyxl.styles import Font, PatternFill, Border, Side, Alignment
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.formatting.rule import ColorScaleRule
from openpyxl.utils import get_column_letter

# ============================================================
# 1. PROJECT PATHS
# ============================================================

PROJECT_DIR = Path(__file__).resolve().parent
REPORTS_DIR = PROJECT_DIR / "reports"
DATABASE_PATH = PROJECT_DIR / "data" / "processed" / "pesapap.db"

REPORTS_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = REPORTS_DIR / "stakeholder_summary.xlsx"

# ============================================================
# 2. LOAD DATABASE
# ============================================================

if not DATABASE_PATH.exists():
    raise FileNotFoundError(f"Database not found: {DATABASE_PATH}")

conn = sqlite3.connect(DATABASE_PATH)

try:
    users = pd.read_sql_query("SELECT * FROM users", conn)
    transactions = pd.read_sql_query("SELECT * FROM transactions", conn)
    onboarding = pd.read_sql_query("SELECT * FROM onboarding", conn)
finally:
    conn.close()

successful = transactions[
    transactions["transaction_status"] == "Successful"
].copy()

# ============================================================
# 3. LOAD LATEST ANALYSIS EXPORTS
# ============================================================

def load_report_csv(filename):
    """Load an existing analysis export or raise a clear error."""
    path = REPORTS_DIR / filename

    if not path.exists():
        raise FileNotFoundError(
            f"Required analysis export not found: {path}"
        )

    return pd.read_csv(path)


product_summary = load_report_csv("product_analysis.csv")
acquisition_summary = load_report_csv("acquisition_analysis.csv")
monthly_summary = load_report_csv("monthly_analysis.csv")
cohort_retention = load_report_csv("cohort_retention.csv")
statistical_results = load_report_csv("statistical_results.csv")

# ============================================================
# 4. KPI SCORECARD
# ============================================================

registered = users["customer_id"].nunique()
active = successful["customer_id"].nunique()

total_transactions = len(transactions)
successful_count = len(successful)

failed_count = (
    transactions["transaction_status"] == "Failed"
).sum()

reversed_count = (
    transactions["transaction_status"] == "Reversed"
).sum()

unknown_count = (
    transactions["transaction_status"] == "Unknown"
).sum()

activation_rate = onboarding["activation_30d"].mean() * 100

success_rate = (
    successful_count / total_transactions * 100
    if total_transactions else 0
)

total_value = successful["amount_kes"].sum()

average_value = (
    successful["amount_kes"].mean()
    if successful_count else 0
)

cohort_retention["period_number"] = pd.to_numeric(
    cohort_retention["period_number"],
    errors="coerce"
)

month1_data = cohort_retention[
    cohort_retention["period_number"] == 1
]

if month1_data.empty:
    raise ValueError("Month 1 retention data is missing.")

month1_retention = month1_data["retention_pct"].mean()

kpis = pd.DataFrame({
    "KPI": [
        "Registered Customers",
        "Active Customers",
        "Active Customer Rate (%)",
        "Total Transactions",
        "Successful Transactions",
        "Failed Transactions",
        "Reversed Transactions",
        "Unknown Status Transactions",
        "Transaction Success Rate (%)",
        "30-Day Activation Rate (%)",
        "Average Month 1 Retention (%)",
        "Total Successful Value (KES)",
        "Average Successful Transaction Value (KES)"
    ],
    "Value": [
        registered,
        active,
        round(active / registered * 100, 2),
        total_transactions,
        successful_count,
        failed_count,
        reversed_count,
        unknown_count,
        round(success_rate, 2),
        round(activation_rate, 2),
        round(month1_retention, 2),
        round(total_value, 2),
        round(average_value, 2)
    ]
})

# ============================================================
# 5. PRODUCT PERFORMANCE
# ============================================================

# Retain Unknown records for transparency.
product_summary = product_summary.sort_values(
    "total_value_kes",
    ascending=False
)

# ============================================================
# 6. TRANSACTION STATUS
# ============================================================

status_summary = (
    transactions.groupby("transaction_status")
    .size()
    .reset_index(name="transaction_count")
)

status_summary["percentage_share"] = (
    status_summary["transaction_count"]
    / total_transactions * 100
).round(2)

# ============================================================
# 7. CUSTOMER SUMMARY
# ============================================================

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
    "total_value_kes",
    ascending=False
)

# ============================================================
# 8. ACQUISITION ANALYSIS
# ============================================================

acquisition_summary = acquisition_summary.sort_values(
    "activation_rate_pct",
    ascending=False
)

# ============================================================
# 9. MONTHLY TRENDS
# ============================================================

monthly_summary = monthly_summary.sort_values(
    "transaction_month"
)

# ============================================================
# 10. COHORT RETENTION
# ============================================================

cohort_retention = cohort_retention.sort_values(
    ["cohort_month", "period_number"]
)

# ============================================================
# 11. BUSINESS RECOMMENDATIONS
# ============================================================

recommendations = pd.DataFrame({
    "Area": [
        "Customer Onboarding",
        "Transaction Reliability",
        "Product Engagement",
        "Customer Segmentation",
        "Customer Retention",
        "Performance Monitoring"
    ],
    "Finding": [
        "Agent acquisition recorded the highest 30-day activation rate.",
        "Failed and reversed transactions represent opportunities for service investigation.",
        "Send Money and Airtime contributed the largest shares of successful transaction value.",
        "Individual customers contributed the majority of successful transaction value.",
        "Average Month 1 cohort retention was 70.01%.",
        "The analysis is based on synthetic customer and transaction records."
    ],
    "Recommendation": [
        "Investigate the agent onboarding experience and identify practices that may improve activation across channels.",
        "Investigate failed and reversed transactions to identify possible service and customer-experience improvements.",
        "Evaluate engagement initiatives around Send Money and Airtime.",
        "Explore suitable engagement strategies for Small Businesses while maintaining Individual customer engagement.",
        "Monitor monthly customer cohorts and investigate opportunities to encourage repeat usage.",
        "Validate the findings using authorised operational data and monitor verified business KPIs."
    ],
    "Measurement": [
        "30-day activation rate by acquisition channel",
        "Transaction success, failure and reversal rates",
        "Successful transaction count and value by product",
        "Customer activity and transaction value by customer type",
        "Month 1 and subsequent cohort retention",
        "Verified operational KPI trends"
    ]
})

# ============================================================
# 12. CREATE EXCEL WORKBOOK
# ============================================================

sheets = {
    "KPI Scorecard": kpis,
    "Product Performance": product_summary,
    "Transaction Status": status_summary,
    "Acquisition Analysis": acquisition_summary,
    "Monthly Trends": monthly_summary,
    "Cohort Retention": cohort_retention,
    "Statistical Results": statistical_results,
    "Customer Summary": customer_summary,
    "Recommendations": recommendations
}

with pd.ExcelWriter(OUTPUT_FILE, engine="openpyxl") as writer:

    for sheet_name, dataframe in sheets.items():
        dataframe.to_excel(
            writer,
            sheet_name=sheet_name,
            index=False
        )

    workbook = writer.book

    # ========================================================
    # 13. PROFESSIONAL WORKBOOK FORMATTING
    # ========================================================

    header_fill = PatternFill(
        fill_type="solid",
        fgColor="154360"
    )

    header_font = Font(
        color="FFFFFF",
        bold=True,
        size=11
    )

    thin_gray = Side(
        style="thin",
        color="D5D8DC"
    )

    for ws in workbook.worksheets:

        ws.freeze_panes = "A2"
        ws.auto_filter.ref = ws.dimensions
        ws.sheet_view.showGridLines = False

        # Header styling
        for cell in ws[1]:
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = Alignment(
                horizontal="center",
                vertical="center",
                wrap_text=True
            )

        ws.row_dimensions[1].height = 30

        # Cell styling and column widths
        for column_cells in ws.columns:

            column_letter = get_column_letter(
                column_cells[0].column
            )

            max_length = max(
                len(str(cell.value or ""))
                for cell in column_cells
            )

            ws.column_dimensions[column_letter].width = min(
                max(max_length + 3, 14),
                42
            )

            for cell in column_cells[1:]:
                cell.alignment = Alignment(
                    vertical="center"
                )

                cell.border = Border(
                    bottom=thin_gray
                )

        # Create Excel tables for filtering and usability
        if ws.max_row >= 2 and ws.max_column >= 1:

            from openpyxl.worksheet.table import Table, TableStyleInfo

            table = Table(
                displayName="Table_" + "".join(
                    c for c in ws.title if c.isalnum()
                ),
                ref=ws.dimensions
            )

            style = TableStyleInfo(
                name="TableStyleMedium2",
                showFirstColumn=False,
                showLastColumn=False,
                showRowStripes=True,
                showColumnStripes=False
            )

            table.tableStyleInfo = style
            ws.add_table(table)

    # ========================================================
    # 14. KPI SCORECARD FORMATTING
    # ========================================================

    ws = workbook["KPI Scorecard"]

    ws.column_dimensions["A"].width = 43
    ws.column_dimensions["B"].width = 22

    for row in range(2, ws.max_row + 1):
        ws.cell(row, 2).number_format = '#,##0.00'

    # ========================================================
    # 15. PRODUCT PERFORMANCE CHART
    # ========================================================

    ws = workbook["Product Performance"]

    chart = BarChart()
    chart.type = "bar"
    chart.style = 10
    chart.title = "Successful Transaction Value by Product"
    chart.x_axis.title = "Transaction Value (KES)"
    chart.y_axis.title = "Product"
    chart.height = 8
    chart.width = 16

    data = Reference(
        ws,
        min_col=3,
        min_row=1,
        max_row=ws.max_row
    )

    categories = Reference(
        ws,
        min_col=1,
        min_row=2,
        max_row=ws.max_row
    )

    chart.add_data(data, titles_from_data=True)
    chart.set_categories(categories)

    ws.add_chart(chart, "F2")

    # ========================================================
    # 16. MONTHLY TRANSACTION CHART
    # ========================================================

    ws = workbook["Monthly Trends"]

    if ws.max_row >= 2:

        chart = LineChart()
        chart.style = 13
        chart.title = "Monthly Successful Transactions"
        chart.y_axis.title = "Successful Transactions"
        chart.x_axis.title = "Month"
        chart.height = 8
        chart.width = 16

        data = Reference(
            ws,
            min_col=3,
            min_row=1,
            max_row=ws.max_row
        )

        categories = Reference(
            ws,
            min_col=1,
            min_row=2,
            max_row=ws.max_row
        )

        chart.add_data(data, titles_from_data=True)
        chart.set_categories(categories)

        ws.add_chart(chart, "F2")

    # ========================================================
    # 17. ACQUISITION ACTIVATION CHART
    # ========================================================

    ws = workbook["Acquisition Analysis"]

    chart = BarChart()
    chart.type = "bar"
    chart.style = 12
    chart.title = "30-Day Activation by Acquisition Channel"
    chart.x_axis.title = "Activation Rate (%)"
    chart.y_axis.title = "Acquisition Channel"
    chart.height = 8
    chart.width = 16

    data = Reference(
        ws,
        min_col=4,
        min_row=1,
        max_row=ws.max_row
    )

    categories = Reference(
        ws,
        min_col=1,
        min_row=2,
        max_row=ws.max_row
    )

    chart.add_data(data, titles_from_data=True)
    chart.set_categories(categories)

    ws.add_chart(chart, "G2")

    # ========================================================
    # 18. COHORT RETENTION CONDITIONAL FORMATTING
    # ========================================================

    ws = workbook["Cohort Retention"]

    retention_column = None

    for cell in ws[1]:
        if cell.value == "retention_pct":
            retention_column = cell.column
            break

    if retention_column and ws.max_row >= 2:

        letter = get_column_letter(retention_column)

        ws.conditional_formatting.add(
            f"{letter}2:{letter}{ws.max_row}",
            ColorScaleRule(
                start_type="min",
                start_color="F1948A",
                mid_type="percentile",
                mid_value=50,
                mid_color="F9E79F",
                end_type="max",
                end_color="82E0AA"
            )
        )

    # ========================================================
    # 19. STATISTICAL RESULTS FORMATTING
    # ========================================================

    ws = workbook["Statistical Results"]

    for column_cells in ws.columns:
        header = str(column_cells[0].value).lower()

        if header in ["p_value", "chi_square", "cramers_v"]:
            for cell in column_cells[1:]:
                cell.number_format = "0.000000"

# ============================================================
# 20. FINAL VERIFICATION
# ============================================================

print("=" * 65)
print("PESAPAP STAKEHOLDER WORKBOOK CREATED")
print("=" * 65)

print("\nWORKBOOK:", OUTPUT_FILE)
print("EXISTS:", OUTPUT_FILE.exists())
print("SIZE:", OUTPUT_FILE.stat().st_size, "bytes")

print("\nKPI VERIFICATION")
print("Registered customers:", registered)
print("Active customers:", active)
print("Total transactions:", total_transactions)
print("Transaction success rate:", round(success_rate, 2), "%")
print("30-day activation:", round(activation_rate, 2), "%")
print("Month 1 retention:", round(month1_retention, 2), "%")
print("Successful transaction value:", round(total_value, 2))

print("\nWORKSHEETS CREATED")
for sheet_name in sheets:
    print("-", sheet_name)

print("\nCustomer summary records:", len(customer_summary))
print("Unknown transaction statuses:", unknown_count)
print("Unknown product records:",
      int((successful["product"] == "Unknown").sum()))

print("\nWORKBOOK GENERATION COMPLETE")
