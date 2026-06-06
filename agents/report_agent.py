from reportlab.pdfgen import canvas

def create_report(text):

    c = canvas.Canvas(
        "reports/report.pdf"
    )

    c.drawString(
        100,
        750,
        text
    )

    c.save()