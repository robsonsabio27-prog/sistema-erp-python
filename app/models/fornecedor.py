from sqlalchemy import Column, Integer, String

from app.core.database import Base


class Fornecedor(Base):
    __tablename__ = "fornecedores"

    id = Column(Integer, primary_key=True, index=True)
    razao_social = Column(String(200), nullable=False)
    cnpj = Column(String(30), unique=True, nullable=False, index=True)
    telefone = Column(String(20), nullable=True)
    email = Column(String(255), nullable=True)
