from sqlalchemy.orm import Session

from app.models.cliente import Cliente
from app.models.produto import Produto
from app.models.venda import Venda
from app.models.estoque import Estoque


class RelatorioService:
    def __init__(self, db: Session):
        self.db = db

    def resumo(self) -> dict:
        total_produtos = self.db.query(Produto).count()
        total_clientes = self.db.query(Cliente).count()
        total_vendas = self.db.query(Venda).count()
        faturamento = sum(v.total for v in self.db.query(Venda).all())
        lucro_estimado = faturamento * 0.2
        return {
            "total_produtos": total_produtos,
            "total_clientes": total_clientes,
            "total_vendas": total_vendas,
            "faturamento": faturamento,
            "lucro_estimado": lucro_estimado,
        }

    def estoque(self) -> list[dict]:
        return [
            {"produto": item.produto.nome, "quantidade": item.quantidade, "estoque_minimo": item.produto.estoque_minimo}
            for item in self.db.query(Estoque).all()
        ]
