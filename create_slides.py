
from reportlab.lib import colors
from reportlab.lib.pagesizes import landscape, A4
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.units import inch
from pathlib import Path

BASE = Path(__file__).resolve().parent
REPORTS = BASE / "reports"
REPORTS.mkdir(exist_ok=True)

output = REPORTS / "slides.pdf"

doc = SimpleDocTemplate(
    str(output),
    pagesize=landscape(A4),
    rightMargin=55,
    leftMargin=55,
    topMargin=45,
    bottomMargin=45
)

styles = getSampleStyleSheet()

title_style = ParagraphStyle(
    "SlideTitle",
    parent=styles["Title"],
    fontSize=27,
    leading=34,
    alignment=TA_CENTER,
    textColor=colors.HexColor("#123456"),
    spaceAfter=25
)

body_style = ParagraphStyle(
    "SlideBody",
    parent=styles["BodyText"],
    fontSize=17,
    leading=27,
    spaceAfter=14
)

small_style = ParagraphStyle(
    "Small",
    parent=styles["BodyText"],
    fontSize=11,
    leading=16,
    alignment=TA_CENTER
)

slides = [
    (
        "PESAPAP CUSTOMER GROWTH & RETENTION",
        [
            "PLP Academy Data Analytics Capstone",
            "Track B: Fintech and Mobile Money",
            "Prepared by: Alex Kinyua Kariuki",
            "Analysis period: January–December 2025",
            "A synthetic-data business analytics project"
        ]
    ),
    (
        "BUSINESS PROBLEM",
        [
            "How can a mobile money platform improve customer activation, transaction engagement and long-term retention?",
            "Key business areas:",
            "• Customer acquisition and onboarding",
            "• Transaction performance and reliability",
            "• Customer segmentation and engagement",
            "• Monthly cohort retention"
        ]
    ),
    (
        "DATA AND METHODOLOGY",
        [
            "6,000 synthetic customer records",
            "50,025 original transaction records",
            "6,000 onboarding records",
            "Six-dimension data quality audit",
            "Python, Pandas, SQLite, SQL and Jupyter",
            "World Bank Global Findex 2025 country-level statistics used separately as external context"
        ]
    ),
    (
        "CUSTOMER ACTIVATION",
        [
            "Registered customers: 6,000",
            "30-day activation rate: 65.33%",
            "Agent acquisition activation: 67.73%",
            "Digital Ads activation: 62.55%",
            "Recommendation: investigate onboarding journeys and improve early customer support."
        ]
    ),
    (
        "TRANSACTION PERFORMANCE",
        [
            "Cleaned transactions: 49,964",
            "Successful transactions: 43,936",
            "Transaction success rate: 87.94%",
            "Successful transaction value: KES 48,412,318.09",
            "Recommendation: investigate failed and reversed transactions to improve reliability."
        ]
    ),
    (
        "PRODUCTS AND ENGAGEMENT",
        [
            "Send Money contributed 37.11% of successful transaction value.",
            "Airtime contributed 29.54%.",
            "Medium-engagement customers represented 65.81% of active customers.",
            "Recommendation: use relevant product education and engagement strategies to encourage repeat usage."
        ]
    ),
    (
        "RETENTION AND STATISTICAL ANALYSIS",
        [
            "Average Month 1 cohort retention: 70.01% across 11 observable cohorts.",
            "December has no complete Month 1 follow-up period.",
            "A chi-square test examined the association between onboarding method and 30-day activation.",
            "Cohort results are descriptive; synthetic data limits real-world generalisation."
        ]
    ),
    (
        "RECOMMENDATIONS AND CONCLUSION",
        [
            "Improve onboarding completion and early activation.",
            "Monitor failed and reversed transactions.",
            "Strengthen engagement across Send Money and Airtime.",
            "Track monthly cohort retention and repeat usage.",
            "Test interventions before scaling them.",
            "All PesaPap findings are based on synthetic data, not actual company performance.",
            "Thank you."
        ]
    )
]

story = []

for index, (heading, bullets) in enumerate(slides):
    story.append(Paragraph(heading, title_style))
    story.append(Spacer(1, 0.25 * inch))

    for bullet in bullets:
        story.append(Paragraph(bullet, body_style))

    story.append(Spacer(1, 0.3 * inch))
    story.append(Paragraph(
        f"PesaPap Analytics | Alex Kinyua Kariuki | Slide {index + 1} of 8",
        small_style
    ))

    if index < len(slides) - 1:
        story.append(PageBreak())

doc.build(story)

print("PRESENTATION PDF CREATED")
print(output)
print("EXISTS:", output.exists())
