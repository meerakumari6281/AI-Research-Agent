from io import BytesIO
from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch


def generate_pdf_report(topic, analysis):

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=50,
        leftMargin=50,
        topMargin=50,
        bottomMargin=50
    )

    styles = getSampleStyleSheet()

    story = []

    story.append(
        Paragraph("AI Research Report", styles["Title"])
    )

    story.append(Spacer(1, 0.3 * inch))

    story.append(
        Paragraph(f"Research Topic: {topic}", styles["Heading2"])
    )

    story.append(Spacer(1, 0.2 * inch))

    # Convert analysis into PDF paragraphs
    for line in analysis.split("\n"):

        line = line.strip()

        if not line:
            story.append(Spacer(1, 0.1 * inch))
            continue

        safe_line = (
            line.replace("&", "&amp;")
                .replace("<", "&lt;")
                .replace(">", "&gt;")
        )

        if line.startswith("#"):
            story.append(
                Paragraph(
                    safe_line.lstrip("# ").strip(),
                    styles["Heading2"]
                )
            )
        else:
            story.append(
                Paragraph(safe_line, styles["BodyText"])
            )

        story.append(Spacer(1, 6))

    document.build(story)

    pdf_data = buffer.getvalue()

    buffer.close()

    return pdf_data