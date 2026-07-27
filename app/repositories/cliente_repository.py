from sqlalchemy.orm import Session

from app.core.exceptions import ConflictError
from app.models.cliente import Cliente
from app.schemas.cliente import ClienteCreate, ClienteUpdate


class ClienteRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, cliente_id: int) -> Cliente | None:
        return self.db.query(Cliente).filter(Cliente.id == cliente_id).first()

    def list(self) -> list[Cliente]:
        return self.db.query(Cliente).all()

    def create(self, data: ClienteCreate) -> Cliente:
        if self.db.query(Cliente).filter(Cliente.documento == data.documento).first():
            raise ConflictError("Documento já cadastrado")
        cliente = Cliente(**data.model_dump())
        self.db.add(cliente)
        self.db.commit()
        self.db.refresh(cliente)
        return cliente

    def update(self, cliente: Cliente, data: ClienteUpdate) -> Cliente:
        for field, value in data.model_dump(exclude_unset=True).items():
            setattr(cliente, field, value)
        self.db.commit()
        self.db.refresh(cliente)
        return cliente

    def delete(self, cliente: Cliente) -> None:
        self.db.delete(cliente)
        self.db.commit()
