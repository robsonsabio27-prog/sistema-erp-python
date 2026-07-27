from sqlalchemy.orm import Session

from app.core.exceptions import BadRequestError, NotFoundError
from app.models.estoque import Estoque
from app.repositories.estoque_repository import EstoqueRepository
from app.schemas.estoque import EstoqueCreate, EstoqueUpdate


class EstoqueService:
    def __init__(self, db: Session):
        self.repo = EstoqueRepository(db)
        self.db = db

    def get(self, produto_id: int) -> Estoque:
        estoque = self.repo.get_by_produto_id(produto_id)
        if not estoque:
            raise NotFoundError("Estoque não encontrado")
        return estoque

    def create(self, data: EstoqueCreate) -> Estoque:
        return self.repo.create(data)

    def update(self, produto_id: int, data: EstoqueUpdate) -> Estoque:
        estoque = self.get(produto_id)
        return self.repo.update(estoque, data)

    def registrar_movimentacao(self, produto_id: int, tipo: str, quantidade: int, referencia: str | None = None) -> None:
        estoque = self.get(produto_id)
        if tipo in {"SAIDA", "AJUSTE_NEGATIVO"} and estoque.quantidade + estoque.reservado < quantidade:
            raise BadRequestError("Quantidade indisponível")
        estoque.quantidade += quantidade if tipo in {"ENTRADA", "AJUSTE_POSITIVO"} else -quantidade
        self.repo.update(estoque, EstoqueUpdate(quantidade=estoque.quantidade, reservado=estoque.reservado))
        self.repo.add_movimentacao(estoque, tipo, quantidade, referencia)
