from sqlalchemy.orm import Session

from app.core.exceptions import NotFoundError
from app.repositories.cliente_repository import ClienteRepository
from app.schemas.cliente import ClienteCreate, ClienteUpdate


class ClienteService:
    def __init__(self, db: Session):
        self.repo = ClienteRepository(db)

    def list(self):
        return self.repo.list()

    def get(self, cliente_id: int):
        cliente = self.repo.get_by_id(cliente_id)
        if not cliente:
            raise NotFoundError("Cliente não encontrado")
        return cliente

    def create(self, data: ClienteCreate):
        return self.repo.create(data)

    def update(self, cliente_id: int, data: ClienteUpdate):
        cliente = self.get(cliente_id)
        return self.repo.update(cliente, data)

    def delete(self, cliente_id: int) -> None:
        cliente = self.get(cliente_id)
        self.repo.delete(cliente)
