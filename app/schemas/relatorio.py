from typing import List

from pydantic import BaseModel


class RelatorioResumo(BaseModel):
    total_produtos: int
    total_clientes: int
    total_vendas: int
    faturamento: float
    lucro_estimado: float


class RelatorioEstoqueItem(BaseModel):
    produto: str
    quantidade: int
    estoque_minimo: int


class RelatorioEstoque(BaseModel):
    itens: List[RelatorioEstoqueItem]
