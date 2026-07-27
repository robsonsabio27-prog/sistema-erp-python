from sqlalchemy.orm import Session

from app.core.exceptions import NotFoundError
from app.repositories.categoria_repository import CategoriaRepository
from app.schemas.categoria import CategoriaCreate, CategoriaUpdate


class CategoriaService:
    def __init__(self, db: Session):
        self.repo = CategoriaRepository(db)

    def list(self):
        return self.repo.list()

    def get(self, categoria_id: int):
        categoria = self.repo.get_by_id(categoria_id)
        if not categoria:
            raise NotFoundError("Categoria não encontrada")
        return categoria

    def create(self, data: CategoriaCreate):
        return self.repo.create(data)

    def update(self, categoria_id: int, data: CategoriaUpdate):
        categoria = self.get(categoria_id)
        return self.repo.update(categoria, data)

    def delete(self, categoria_id: int) -> None:
        categoria = self.get(categoria_id)
        self.repo.delete(categoria)
