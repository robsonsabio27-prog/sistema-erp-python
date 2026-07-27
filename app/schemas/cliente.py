from typing import Optional

from pydantic import BaseModel, EmailStr, Field


class ClienteBase(BaseModel):
    nome: str = Field(min_length=1)
    documento: str = Field(min_length=1)
    telefone: Optional[str] = None
    email: Optional[EmailStr] = None
    endereco: Optional[str] = None


class ClienteCreate(ClienteBase):
    pass


class ClienteUpdate(ClienteBase):
    nome: Optional[str] = None
    documento: Optional[str] = None


class ClienteOut(ClienteBase):
    id: int

    class Config:
        from_attributes = True
