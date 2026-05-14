from pydantic import BaseModel
from typing import Optional

class LoginRequest(BaseModel):
    username: str
    password: str


class LoginResponse(BaseModel):
    message: str
    usuario: str



class CertRequest(BaseModel):
    cedula: str
    usuario: str
    observaciones: Optional[str] = ""
