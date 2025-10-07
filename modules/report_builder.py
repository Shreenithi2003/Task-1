from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4

def build_pdf_report(summary_text, chart_paths, output_path="output_reports/final_report.pdf"):
    """
    Build a structured PDF report with summary text and embedded charts.
    """
    styles = getSampleStyleSheet()
    doc = SimpleDocTemplate(output_path, pagesize=A4)
    elements = []

    # Title
    elements.append(Paragraph("Automated Report", styles["Title"]))
    elements.append(Spacer(1, 12))

    # Add summary text (split by section)
    for section in summary_text.split("\n"):
        if section.strip():
            elements.append(Paragraph(section.strip(), styles["Normal"]))
            elements.append(Spacer(1, 10))

    # Add charts
    for chart in chart_paths:
        elements.append(Image(chart, width=400, height=250))
        elements.append(Spacer(1, 20))

    doc.build(elements)
    print(f"✅ PDF report generated: {output_path}")
