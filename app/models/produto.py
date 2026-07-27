from sqlalchemy import Boolean, Column, Float, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from app.core.database import Base


class Produto(Base):
    __tablename__ = "produtos"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(150), nullable=False)
    sku = Column(String(100), unique=True, nullable=False, index=True)
    codigo_barras = Column(String(100), nullable=True)
    descricao = Column(String(500), nullable=True)
    preco_custo = Column(Float, nullable=False)
    preco_venda = Column(Float, nullable=False)
    categoria_id = Column(Integer, ForeignKey("categorias.id"), nullable=True)
    fornecedor_id = Column(Integer, ForeignKey("fornecedores.id"), nullable=True)
    estoque_minimo = Column(Integer, nullable=False, default=0)
    ativo = Column(Boolean, default=True, nullable=False)

    categoria = relationship("Categoria")
    fornecedor = relationship("Fornecedor")
    estoque = relationship("Estoque", back_populates="produto", uselist=False)
    itens_venda = relationship("ItemVenda", back_populates="produto")
