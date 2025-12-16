from pydantic import BaseModel
from typing import Optional

# ===============================
# LOGIN
# ===============================
class LoginRequest(BaseModel):
    username: str
    password: str


class LoginResponse(BaseModel):
    message: str
    usuario: str


# ===============================
# CERTIFICACIÓN
# ===============================
class CertRequest(BaseModel):
    cedula: str
    usuario: str
    observaciones: Optional[str] = ""
