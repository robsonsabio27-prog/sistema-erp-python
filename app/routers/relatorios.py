from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.relatorio import RelatorioResumo
from app.services.relatorio_service import RelatorioService

router = APIRouter(prefix="/relatorios", tags=["relatorios"])


@router.get("/resumo", response_model=RelatorioResumo)
def resumo(db: Session = Depends(get_db)) -> RelatorioResumo:
    return RelatorioService(db).resumo()


@router.get("/estoque")
def estoque(db: Session = Depends(get_db)):
    return RelatorioService(db).estoque()
