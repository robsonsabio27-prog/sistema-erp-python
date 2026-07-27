from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, Field


class ItemVendaInput(BaseModel):
    produto_id: int
    quantidade: int = Field(gt=0)
    preco_unitario: float = Field(ge=0)


class VendaCreate(BaseModel):
    cliente_id: int
    desconto: float = Field(ge=0)
    itens: List[ItemVendaInput]


class VendaOut(BaseModel):
    id: int
    usuario_id: int
    cliente_id: int
    data: datetime
    subtotal: float
    desconto: float
    total: float
    status: str

    class Config:
        from_attributes = True
