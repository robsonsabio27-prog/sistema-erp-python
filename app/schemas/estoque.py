from typing import Optional

from pydantic import BaseModel, Field


class EstoqueBase(BaseModel):
    produto_id: int
    quantidade: int = Field(ge=0)
    reservado: int = Field(ge=0)
    localizacao: Optional[str] = None


class EstoqueCreate(EstoqueBase):
    pass


class EstoqueUpdate(BaseModel):
    quantidade: Optional[int] = Field(default=None, ge=0)
    reservado: Optional[int] = Field(default=None, ge=0)
    localizacao: Optional[str] = None


class EstoqueOut(EstoqueBase):
    id: int

    class Config:
        from_attributes = True
