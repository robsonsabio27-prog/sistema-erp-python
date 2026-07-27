from sqlalchemy.orm import Session

from app.core.exceptions import NotFoundError
from app.repositories.produto_repository import ProdutoRepository
from app.schemas.produto import ProdutoCreate, ProdutoUpdate


class ProdutoService:
    def __init__(self, db: Session):
        self.repo = ProdutoRepository(db)

    def list(self):
        return self.repo.list()

    def get(self, produto_id: int):
        produto = self.repo.get_by_id(produto_id)
        if not produto:
            raise NotFoundError("Produto não encontrado")
        return produto

    def create(self, data: ProdutoCreate):
        return self.repo.create(data)

    def update(self, produto_id: int, data: ProdutoUpdate):
        produto = self.get(produto_id)
        return self.repo.update(produto, data)

    def delete(self, produto_id: int) -> None:
        produto = self.get(produto_id)
        self.repo.delete(produto)
