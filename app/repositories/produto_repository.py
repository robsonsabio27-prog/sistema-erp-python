from sqlalchemy.orm import Session

from app.core.exceptions import ConflictError
from app.models.produto import Produto
from app.schemas.produto import ProdutoCreate, ProdutoUpdate


class ProdutoRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, produto_id: int) -> Produto | None:
        return self.db.query(Produto).filter(Produto.id == produto_id).first()

    def get_by_sku(self, sku: str) -> Produto | None:
        return self.db.query(Produto).filter(Produto.sku == sku).first()

    def list(self) -> list[Produto]:
        return self.db.query(Produto).all()

    def create(self, data: ProdutoCreate) -> Produto:
        if self.get_by_sku(data.sku):
            raise ConflictError("SKU já cadastrado")
        produto = Produto(**data.model_dump())
        self.db.add(produto)
        self.db.commit()
        self.db.refresh(produto)
        return produto

    def update(self, produto: Produto, data: ProdutoUpdate) -> Produto:
        for field, value in data.model_dump(exclude_unset=True).items():
            setattr(produto, field, value)
        self.db.commit()
        self.db.refresh(produto)
        return produto

    def delete(self, produto: Produto) -> None:
        self.db.delete(produto)
        self.db.commit()
