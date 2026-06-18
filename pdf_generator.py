# from reportlab.platypus import SimpleDocTemplate, Paragraph
# from reportlab.lib.styles import getSampleStyleSheet


# def create_pdf(data):

#     pdf_file = "Board_Note.pdf"

#     doc = SimpleDocTemplate(pdf_file)

#     styles = getSampleStyleSheet()

#     content = []

#     for key, value in data.items():

#         content.append(
#             Paragraph(
#                 f"<b>{key}</b>: {value}",
#                 styles["Normal"]
#             )
#         )

#     doc.build(content)

#     return pdf_file


from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from datetime import datetime


def create_pdf(data):

    pdf_file = "Board_Note.pdf"

    doc = SimpleDocTemplate(pdf_file)

    styles = getSampleStyleSheet()

    content = []

    # --------------------------------------------------
    # Header Table
    # --------------------------------------------------

    current_date = datetime.now().strftime("%d %B %Y")

    table_data = [
        ["Reference No", data.get("reference_no", "")],
        ["Department", data.get("department", "")],
        ["Note Date", current_date],
        ["Critical Theme", data.get("critical_theme", "")],
        ["Agenda Number", data.get("agenda_number", "")],
        ["Meeting Date", data.get("meeting_date", "")]
    ]

    table = Table(
        table_data,
        colWidths=[150, 350]
    )

    table.setStyle(
        TableStyle([
            ('BACKGROUND', (0, 0), (0, -1), colors.lightgrey),
            ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
            ('TOPPADDING', (0, 0), (-1, -1), 8),
        ])
    )

    content.append(table)
    content.append(Spacer(1, 20))

    # --------------------------------------------------
    # Purpose
    # --------------------------------------------------

    content.append(
        Paragraph("<b>1. Purpose</b>", styles["Heading2"])
    )

    content.append(
        Paragraph(
            str(data.get("purpose", "")),
            styles["Normal"]
        )
    )

    content.append(Spacer(1, 10))

    # --------------------------------------------------
    # Periodicity
    # --------------------------------------------------

    content.append(
        Paragraph("<b>2. Periodicity</b>", styles["Heading2"])
    )

    content.append(
        Paragraph(
            str(data.get("periodicity", "")),
            styles["Normal"]
        )
    )

    content.append(Spacer(1, 10))

    # --------------------------------------------------
    # Subject
    # --------------------------------------------------

    content.append(
        Paragraph("<b>3. Subject</b>", styles["Heading2"])
    )

    content.append(
        Paragraph(
            str(data.get("subject", "")),
            styles["Normal"]
        )
    )

    content.append(Spacer(1, 10))

    # --------------------------------------------------
    # Scope of Note
    # --------------------------------------------------

    content.append(
        Paragraph("<b>4. Scope of Note</b>", styles["Heading2"])
    )

    scope_items = data.get("scope_of_note", [])

    if isinstance(scope_items, list):

        for index, item in enumerate(scope_items, start=1):

            if isinstance(item, dict):
                scope_text = item.get("type", "")
            else:
                scope_text = str(item)

            content.append(
                Paragraph(
                    f"{index}. {scope_text}",
                    styles["Normal"]
                )
            )

    content.append(Spacer(1, 10))

    # --------------------------------------------------
    # Executive Summary
    # --------------------------------------------------

    content.append(
        Paragraph("<b>5. Executive Summary</b>", styles["Heading2"])
    )

    content.append(
        Paragraph(
            str(data.get("executive_summary", "")),
            styles["Normal"]
        )
    )

    content.append(Spacer(1, 10))

    # --------------------------------------------------
    # Content of Note
    # --------------------------------------------------

    content.append(
        Paragraph("<b>6. Content of Note</b>", styles["Heading2"])
    )

    content.append(
        Paragraph(
            str(data.get("content_of_note", "")),
            styles["Normal"]
        )
    )

    doc.build(content)

    return pdf_file