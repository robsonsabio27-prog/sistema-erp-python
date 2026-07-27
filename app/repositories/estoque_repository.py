from sqlalchemy.orm import Session

from app.models.estoque import Estoque
from app.models.movimentacao import Movimentacao
from app.schemas.estoque import EstoqueCreate, EstoqueUpdate


class EstoqueRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_produto_id(self, produto_id: int) -> Estoque | None:
        return self.db.query(Estoque).filter(Estoque.produto_id == produto_id).first()

    def list(self) -> list[Estoque]:
        return self.db.query(Estoque).all()

    def create(self, data: EstoqueCreate) -> Estoque:
        estoque = Estoque(**data.model_dump())
        self.db.add(estoque)
        self.db.commit()
        self.db.refresh(estoque)
        return estoque

    def update(self, estoque: Estoque, data: EstoqueUpdate) -> Estoque:
        for field, value in data.model_dump(exclude_unset=True).items():
            setattr(estoque, field, value)
        self.db.commit()
        self.db.refresh(estoque)
        return estoque

    def add_movimentacao(self, estoque: Estoque, tipo: str, quantidade: int, referencia: str | None = None) -> Movimentacao:
        movimentacao = Movimentacao(estoque_id=estoque.id, tipo=tipo, quantidade=quantidade, referencia=referencia)
        self.db.add(movimentacao)
        self.db.commit()
        self.db.refresh(movimentacao)
        return movimentacao
