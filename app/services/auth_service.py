from sqlalchemy.orm import Session

from app.core.exceptions import UnauthorizedError
from app.core.security import create_access_token, create_refresh_token, verify_password
from app.models.usuario import Usuario
from app.repositories.usuario_repository import UsuarioRepository
from app.schemas.auth import LoginRequest, TokenResponse


class AuthService:
    def __init__(self, db: Session):
        self.repo = UsuarioRepository(db)

    def login(self, data: LoginRequest) -> TokenResponse:
        usuario = self.repo.get_by_email(str(data.email))
        if not usuario or not verify_password(data.senha, usuario.senha_hash):
            raise UnauthorizedError("Credenciais inválidas")
        access_token = create_access_token(str(usuario.id))
        refresh_token = create_refresh_token(str(usuario.id))
        return TokenResponse(access_token=access_token, refresh_token=refresh_token)

    def refresh(self, refresh_token: str) -> TokenResponse:
        from app.core.security import decode_token

        payload = decode_token(refresh_token)
        if payload.get("type") != "refresh":
            raise UnauthorizedError("Refresh token inválido")
        access_token = create_access_token(payload.get("sub", ""))
        new_refresh_token = create_refresh_token(payload.get("sub", ""))
        return TokenResponse(access_token=access_token, refresh_token=new_refresh_token)
