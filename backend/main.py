from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pathlib import Path

from .routes import router


BASE_DIR = Path(_file_).resolve().parent
ASSETS_DIR = BASE_DIR.parent / "frontend" / "assets"


app = FastAPI(
    title="CertiBank - Generador de Certificaciones",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.mount(
    "/assets",
    StaticFiles(directory=str(ASSETS_DIR)),
    name="assets"
)


app.include_router(router, prefix="/api")


@app.get("/")
def home():
    return {"message": "API CertiBank corriendo correctamente"}