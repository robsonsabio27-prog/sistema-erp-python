from sqlalchemy.orm import Session

from app.models.item_venda import ItemVenda
from app.models.venda import Venda
from app.schemas.venda import VendaCreate


class VendaRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, usuario_id: int, data: VendaCreate) -> Venda:
        venda = Venda(
            usuario_id=usuario_id,
            cliente_id=data.cliente_id,
            subtotal=0.0,
            desconto=data.desconto,
            total=0.0,
            status="ATIVA",
        )
        self.db.add(venda)
        self.db.commit()
        self.db.refresh(venda)
        return venda

    def add_item(self, venda: Venda, produto_id: int, quantidade: int, preco_unitario: float) -> ItemVenda:
        item = ItemVenda(
            venda_id=venda.id,
            produto_id=produto_id,
            quantidade=quantidade,
            preco_unitario=preco_unitario,
            subtotal=quantidade * preco_unitario,
        )
        self.db.add(item)
        self.db.commit()
        self.db.refresh(item)
        return item

    def get_by_id(self, venda_id: int) -> Venda | None:
        return self.db.query(Venda).filter(Venda.id == venda_id).first()

    def list(self) -> list[Venda]:
        return self.db.query(Venda).all()

    def update(self, venda: Venda) -> Venda:
        self.db.commit()
        self.db.refresh(venda)
        return venda
