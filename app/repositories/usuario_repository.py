from sqlalchemy.orm import Session

from app.core.exceptions import ConflictError, NotFoundError
from app.models.usuario import Usuario
from app.schemas.usuario import UsuarioCreate, UsuarioUpdate
from app.core.security import hash_password


class UsuarioRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_email(self, email: str) -> Usuario | None:
        return self.db.query(Usuario).filter(Usuario.email == email).first()

    def get_by_id(self, usuario_id: int) -> Usuario | None:
        return self.db.query(Usuario).filter(Usuario.id == usuario_id).first()

    def list(self) -> list[Usuario]:
        return self.db.query(Usuario).all()

    def create(self, data: UsuarioCreate) -> Usuario:
        if self.get_by_email(data.email):
            raise ConflictError("E-mail já cadastrado")
        usuario = Usuario(
            nome=data.nome,
            email=str(data.email),
            senha_hash=hash_password(data.senha),
            cargo=data.cargo,
            ativo=data.ativo,
        )
        self.db.add(usuario)
        self.db.commit()
        self.db.refresh(usuario)
        return usuario

    def update(self, usuario: Usuario, data: UsuarioUpdate) -> Usuario:
        if data.nome is not None:
            usuario.nome = data.nome
        if data.email is not None:
            usuario.email = str(data.email)
        if data.cargo is not None:
            usuario.cargo = data.cargo
        if data.ativo is not None:
            usuario.ativo = data.ativo
        self.db.commit()
        self.db.refresh(usuario)
        return usuario

    def delete(self, usuario: Usuario) -> None:
        self.db.delete(usuario)
        self.db.commit()
