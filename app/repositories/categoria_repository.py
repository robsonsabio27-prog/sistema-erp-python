from sqlalchemy.orm import Session

from app.core.exceptions import ConflictError
from app.models.categoria import Categoria
from app.schemas.categoria import CategoriaCreate, CategoriaUpdate


class CategoriaRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, categoria_id: int) -> Categoria | None:
        return self.db.query(Categoria).filter(Categoria.id == categoria_id).first()

    def list(self) -> list[Categoria]:
        return self.db.query(Categoria).all()

    def create(self, data: CategoriaCreate) -> Categoria:
        if self.db.query(Categoria).filter(Categoria.nome == data.nome).first():
            raise ConflictError("Categoria já cadastrada")
        categoria = Categoria(nome=data.nome)
        self.db.add(categoria)
        self.db.commit()
        self.db.refresh(categoria)
        return categoria

    def update(self, categoria: Categoria, data: CategoriaUpdate) -> Categoria:
        if data.nome is not None:
            categoria.nome = data.nome
        self.db.commit()
        self.db.refresh(categoria)
        return categoria

    def delete(self, categoria: Categoria) -> None:
        self.db.delete(categoria)
        self.db.commit()
