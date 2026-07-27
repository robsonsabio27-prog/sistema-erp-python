from sqlalchemy.orm import Session

from app.core.exceptions import NotFoundError
from app.repositories.fornecedor_repository import FornecedorRepository
from app.schemas.fornecedor import FornecedorCreate, FornecedorUpdate


class FornecedorService:
    def __init__(self, db: Session):
        self.repo = FornecedorRepository(db)

    def list(self):
        return self.repo.list()

    def get(self, fornecedor_id: int):
        fornecedor = self.repo.get_by_id(fornecedor_id)
        if not fornecedor:
            raise NotFoundError("Fornecedor não encontrado")
        return fornecedor

    def create(self, data: FornecedorCreate):
        return self.repo.create(data)

    def update(self, fornecedor_id: int, data: FornecedorUpdate):
        fornecedor = self.get(fornecedor_id)
        return self.repo.update(fornecedor, data)

    def delete(self, fornecedor_id: int) -> None:
        fornecedor = self.get(fornecedor_id)
        self.repo.delete(fornecedor)
