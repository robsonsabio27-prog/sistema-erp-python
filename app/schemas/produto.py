from typing import Optional

from pydantic import BaseModel, Field


class ProdutoBase(BaseModel):
    nome: str = Field(min_length=1)
    sku: str = Field(min_length=1)
    codigo_barras: Optional[str] = None
    descricao: Optional[str] = None
    preco_custo: float = Field(ge=0)
    preco_venda: float = Field(ge=0)
    categoria_id: Optional[int] = None
    fornecedor_id: Optional[int] = None
    estoque_minimo: int = Field(ge=0)
    ativo: bool = True


class ProdutoCreate(ProdutoBase):
    pass


class ProdutoUpdate(ProdutoBase):
    nome: Optional[str] = None
    sku: Optional[str] = None
    preco_custo: Optional[float] = Field(default=None, ge=0)
    preco_venda: Optional[float] = Field(default=None, ge=0)
    estoque_minimo: Optional[int] = Field(default=None, ge=0)


class ProdutoOut(ProdutoBase):
    id: int

    class Config:
        from_attributes = True
