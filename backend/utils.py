from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from datetime import datetime
from supabase import create_client, Client
from dotenv import load_dotenv
import os

load_dotenv ()

def generate_pdf(data: dict, pdf_path: str, observaciones: str = ""):
    os.makedirs(os.path.dirname(pdf_path), exist_ok=True)

    doc = SimpleDocTemplate(
        pdf_path,
        pagesize=letter,
        rightMargin=72,
        leftMargin=72,
        topMargin=90,
        bottomMargin=72
    )

    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name="Right", alignment=2, fontSize=10))
    styles.add(ParagraphStyle(name="TitleBold", fontSize=12, fontName="Helvetica-Bold"))

    elements = []

    # ENCABEZADO
    fecha = datetime.now().strftime("%d de %B de %Y")
    elements.append(Paragraph(fecha, styles["Right"]))
    elements.append(Paragraph("Santo Domingo, D.N.", styles["Right"]))
    elements.append(Spacer(1, 0.4 * inch))

    cliente = data["cliente"]
    elements.append(Paragraph(
        f"Certificamos que el/la señor(a) <b>{cliente['nombre']}</b>, "
        f"portador(a) de la cédula <b>{cliente['cedula']}</b>, mantiene los "
        f"siguientes productos con nuestra institución:",
        styles["Normal"]
    ))
    elements.append(Spacer(1, 0.4 * inch))

    # PRÉSTAMOS
    for p in data["prestamos"]:
        elements.append(Paragraph(f"Préstamo No. {p['numero_prestamo']}", styles["TitleBold"]))
        elements.append(Paragraph(f"Moneda: {p['moneda']}", styles["Normal"]))
        elements.append(Paragraph(f"Saldo capital: RD$ {p['saldo_capital']:,.2f}", styles["Normal"]))
        elements.append(Paragraph(f"Estado: {p['estado']}", styles["Normal"]))
        elements.append(Spacer(1, 0.2 * inch))

    # CERTIFICADOS
    for c in data["certificados"]:
        elements.append(Paragraph(f"Certificado No. {c['numero_certificado']}", styles["TitleBold"]))
        elements.append(Paragraph(f"Moneda: {c['moneda']}", styles["Normal"]))
        elements.append(Paragraph(f"Monto inversión: RD$ {c['monto_inversion']:,.2f}", styles["Normal"]))
        elements.append(Paragraph(f"Estado: {c['estado']}", styles["Normal"]))
        elements.append(Spacer(1, 0.2 * inch))

    # OBSERVACIONES
    if observaciones:
        elements.append(Spacer(1, 0.3 * inch))
        elements.append(Paragraph(f"<b>Observaciones:</b> {observaciones}", styles["Normal"]))

    # FIRMA
    elements.append(Spacer(1, 1 * inch))
    elements.append(Paragraph("Atentamente,", styles["Normal"]))
    elements.append(Spacer(1, 0.6 * inch))
    elements.append(Paragraph("______________________________", styles["Normal"]))
    elements.append(Paragraph("Gerente de Sucursal", styles["Normal"]))

    doc.build(elements)
