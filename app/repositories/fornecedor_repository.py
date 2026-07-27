from sqlalchemy.orm import Session

from app.core.exceptions import ConflictError
from app.models.fornecedor import Fornecedor
from app.schemas.fornecedor import FornecedorCreate, FornecedorUpdate


class FornecedorRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, fornecedor_id: int) -> Fornecedor | None:
        return self.db.query(Fornecedor).filter(Fornecedor.id == fornecedor_id).first()

    def list(self) -> list[Fornecedor]:
        return self.db.query(Fornecedor).all()

    def create(self, data: FornecedorCreate) -> Fornecedor:
        if self.db.query(Fornecedor).filter(Fornecedor.cnpj == data.cnpj).first():
            raise ConflictError("CNPJ já cadastrado")
        fornecedor = Fornecedor(**data.model_dump())
        self.db.add(fornecedor)
        self.db.commit()
        self.db.refresh(fornecedor)
        return fornecedor

    def update(self, fornecedor: Fornecedor, data: FornecedorUpdate) -> Fornecedor:
        for field, value in data.model_dump(exclude_unset=True).items():
            setattr(fornecedor, field, value)
        self.db.commit()
        self.db.refresh(fornecedor)
        return fornecedor

    def delete(self, fornecedor: Fornecedor) -> None:
        self.db.delete(fornecedor)
        self.db.commit()
