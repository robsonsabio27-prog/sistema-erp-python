from sqlalchemy.orm import Session

from app.core.exceptions import ConflictError, NotFoundError
from app.repositories.usuario_repository import UsuarioRepository
from app.schemas.usuario import UsuarioCreate, UsuarioUpdate


class UsuarioService:
    def __init__(self, db: Session):
        self.repo = UsuarioRepository(db)

    def list(self) -> list:
        return self.repo.list()

    def get(self, usuario_id: int):
        usuario = self.repo.get_by_id(usuario_id)
        if not usuario:
            raise NotFoundError("Usuário não encontrado")
        return usuario

    def create(self, data: UsuarioCreate):
        return self.repo.create(data)

    def update(self, usuario_id: int, data: UsuarioUpdate):
        usuario = self.get(usuario_id)
        return self.repo.update(usuario, data)

    def delete(self, usuario_id: int) -> None:
        usuario = self.get(usuario_id)
        self.repo.delete(usuario)
