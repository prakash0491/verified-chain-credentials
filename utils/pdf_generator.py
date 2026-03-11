from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
import os

CERT_DIR = "/app/certificates"


def generate_certificate(name, degree, qr_path, filename):

    os.makedirs(CERT_DIR, exist_ok=True)

    pdf_path = os.path.join(CERT_DIR, f"{filename}.pdf")

    c = canvas.Canvas(pdf_path, pagesize=A4)

    c.setFont("Helvetica-Bold", 18)
    c.drawString(170, 780, "UNIVERSITY CERTIFICATE")

    c.setFont("Helvetica", 14)
    c.drawString(120, 720, f"Name: {name}")
    c.drawString(120, 690, f"Degree: {degree}")

    # embed QR
    if os.path.exists(qr_path):
        qr_image = ImageReader(qr_path)
        c.drawImage(qr_image, 220, 500, width=150, height=150)
        print("✅ QR embedded into PDF")
    else:
        print("❌ QR not found:", qr_path)

    c.save()

    print(f"✅ PDF created: {pdf_path}")

    return pdf_path