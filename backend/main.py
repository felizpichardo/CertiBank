from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pathlib import Path

from .routes import router

# ===============================
# RUTAS BASE (SEGURAS EN WINDOWS)
# ===============================
BASE_DIR = Path(_file_).resolve().parent
ASSETS_DIR = BASE_DIR.parent / "frontend" / "assets"

# ===============================
# APP
# ===============================
app = FastAPI(
    title="CertiBank - Generador de Certificaciones",
    version="1.0.0"
)

# ===============================
# CORS
# ===============================
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # en producción se limita
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ===============================
# ARCHIVOS ESTÁTICOS (PDF)
# ===============================
app.mount(
    "/assets",
    StaticFiles(directory=str(ASSETS_DIR)),
    name="assets"
)

# ===============================
# RUTAS API
# ===============================
app.include_router(router, prefix="/api")

# ===============================
# HEALTH CHECK
# ===============================
@app.get("/")
def home():
    return {"message": "API CertiBank corriendo correctamente"}