import os
from dotenv import load_dotenv
from supabase import create_client, Client
from typing import Optional, Dict

# ===============================
# CONFIGURACIÓN SUPABASE
# ===============================
load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

if not SUPABASE_URL or not SUPABASE_KEY:
    raise ValueError("Faltan las credenciales de Supabase en el .env")

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

# ===============================
# USUARIOS
# ===============================
def validar_usuario(username: str, password: str) -> bool:
    response = supabase.table("Users") \
        .select("id") \
        .eq("username", username) \
        .eq("password", password) \
        .execute()

    return bool(response.data)

# ===============================
# CLIENTE + PRODUCTOS
# ===============================
def get_cliente_data(cedula: str) -> Optional[Dict]:
    cliente_res = supabase.table("clientes") \
        .select("*") \
        .eq("cedula", cedula) \
        .execute()

    if not cliente_res.data:
        return None

    prestamos = supabase.table("prestamos") \
        .select("*") \
        .eq("cliente_cedula", cedula) \
        .execute().data

    certificados = supabase.table("certificados") \
        .select("*") \
        .eq("cliente_cedula", cedula) \
        .execute().data

    return {
        "cliente": cliente_res.data[0],
        "prestamos": prestamos,
        "certificados": certificados
    }

# ===============================
# LOG CERTIFICACIÓN
# ===============================
def log_certificacion(cedula: str, usuario: str, archivo: str, observaciones: str):
    supabase.table("certificaciones_emitidas").insert({
        "cedula_cliente": cedula,
        "usuario": usuario,
        "archivo_pdf": archivo,
        "observaciones": observaciones
    }).execute()