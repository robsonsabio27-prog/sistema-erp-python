from sqlalchemy.orm import Session

from app.core.exceptions import BadRequestError, NotFoundError
from app.models.venda import Venda
from app.repositories.venda_repository import VendaRepository
from app.schemas.venda import VendaCreate
from app.services.estoque_service import EstoqueService


class VendaService:
    def __init__(self, db: Session):
        self.repo = VendaRepository(db)
        self.estoque_service = EstoqueService(db)
        self.db = db

    def create(self, usuario_id: int, data: VendaCreate) -> Venda:
        venda = self.repo.create(usuario_id, data)
        subtotal = 0.0
        for item in data.itens:
            produto = self.db.query(__import__("app.models.produto", fromlist=["Produto"]).Produto).filter_by(id=item.produto_id).first()
            if not produto:
                raise NotFoundError("Produto não encontrado")
            if produto.estoque is None:
                raise BadRequestError("Produto sem estoque")
            if item.quantidade > produto.estoque.quantidade:
                raise BadRequestError("Quantidade indisponível")
            self.db.flush()
            self.repo.add_item(venda, item.produto_id, item.quantidade, item.preco_unitario)
            subtotal += item.quantidade * item.preco_unitario
            self.estoque_service.registrar_movimentacao(item.produto_id, "SAIDA", item.quantidade, f"Venda {venda.id}")
        venda.subtotal = subtotal
        venda.total = subtotal - data.desconto
        self.repo.update(venda)
        return venda

    def cancel(self, venda_id: int) -> Venda:
        venda = self.repo.get_by_id(venda_id)
        if not venda:
            raise NotFoundError("Venda não encontrada")
        for item in venda.itens:
            self.estoque_service.registrar_movimentacao(item.produto_id, "ENTRADA", item.quantidade, f"Cancelamento {venda.id}")
        venda.status = "CANCELADA"
        self.repo.update(venda)
        return venda
