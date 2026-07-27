from sqlalchemy import Column, Float, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from app.core.database import Base


class Estoque(Base):
    __tablename__ = "estoques"

    id = Column(Integer, primary_key=True, index=True)
    produto_id = Column(Integer, ForeignKey("produtos.id"), unique=True, nullable=False)
    quantidade = Column(Integer, nullable=False, default=0)
    reservado = Column(Integer, nullable=False, default=0)
    localizacao = Column(String(100), nullable=True)

    produto = relationship("Produto", back_populates="estoque")
    movimentacoes = relationship("Movimentacao", back_populates="estoque")
