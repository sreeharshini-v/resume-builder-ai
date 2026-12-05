from io import BytesIO
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable
from reportlab.lib.units import mm
from xml.sax.saxutils import escape

def create_pdf(data):
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4, rightMargin=18*mm, leftMargin=18*mm,
                            topMargin=16*mm, bottomMargin=16*mm)
    styles = getSampleStyleSheet()
    name_style = ParagraphStyle("Name", parent=styles["Title"], textColor=colors.HexColor("#183153"), fontSize=23, spaceAfter=4)
    heading = ParagraphStyle("Section", parent=styles["Heading2"], textColor=colors.HexColor("#2563eb"), fontSize=12, spaceBefore=12, spaceAfter=5)
    body = styles["BodyText"]
    story = []
    def p(value, style=body):
        if value: story.append(Paragraph(escape(str(value)).replace("\n","<br/>"), style))
    personal = data.get("personal", {})
    p(personal.get("name","Your Name"), name_style)
    p(" | ".join(x for x in [personal.get("email"),personal.get("phone"),personal.get("location"),personal.get("linkedin")] if x))
    p(personal.get("website"))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#dbe3ef"), spaceBefore=7, spaceAfter=5))
    sections = [
        ("Professional Summary", data.get("summary","")),
        ("Work Experience", data.get("experience","")),
        ("Education", data.get("education","")),
        ("Skills", data.get("skills","")),
        ("Projects", data.get("projects","")),
        ("Certifications", data.get("certifications",""))
    ]
    for title, content in sections:
        if content:
            p(title, heading); p(content)
    doc.build(story)
    return buffer.getvalue()
