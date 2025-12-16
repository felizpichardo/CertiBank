from fastapi import APIRouter, HTTPException, status
from uuid import uuid4
import os

from .db import get_cliente_data, log_certificacion
from .utils import generate_pdf
from .models import CertRequest

router = APIRouter()

@router.post("/generar_certificacion", status_code=status.HTTP_201_CREATED)
def generar_certificacion(req: CertRequest):

    # 1️⃣ Validar cliente
    data = get_cliente_data(req.cedula)
    if not data:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Cliente no encontrado"
        )

    # 2️⃣ Crear PDF
    filename = f"cert_{uuid4().hex}.pdf"
    pdf_dir = os.path.join("frontend", "assets", "pdfs")
    os.makedirs(pdf_dir, exist_ok=True)
    pdf_path = os.path.join(pdf_dir, filename)

    try:
        generate_pdf(data, pdf_path, req.observaciones)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error al generar PDF: {str(e)}"
        )

    # 3️⃣ Registrar emisión
    log_certificacion(
        cedula=req.cedula,
        usuario=req.usuario,
        archivo=filename,
        observaciones=req.observaciones
    )

    return {
        "message": "Certificación generada correctamente",
        "pdf_url": f"/assets/pdfs/{filename}"
    }
