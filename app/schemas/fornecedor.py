from typing import Optional

from pydantic import BaseModel, EmailStr, Field


class FornecedorBase(BaseModel):
    razao_social: str = Field(min_length=1)
    cnpj: str = Field(min_length=1)
    telefone: Optional[str] = None
    email: Optional[EmailStr] = None


class FornecedorCreate(FornecedorBase):
    pass


class FornecedorUpdate(FornecedorBase):
    razao_social: Optional[str] = None
    cnpj: Optional[str] = None


class FornecedorOut(FornecedorBase):
    id: int

    class Config:
        from_attributes = True
