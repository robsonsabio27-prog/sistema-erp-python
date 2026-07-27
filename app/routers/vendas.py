from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.exceptions import AppError
from app.schemas.venda import VendaCreate, VendaOut
from app.services.venda_service import VendaService

router = APIRouter(prefix="/vendas", tags=["vendas"])


@router.get("", response_model=list[VendaOut])
def list_vendas(db: Session = Depends(get_db)) -> list[VendaOut]:
    return VendaService(db).repo.list()


@router.post("", response_model=VendaOut, status_code=status.HTTP_201_CREATED)
def create_venda(data: VendaCreate, db: Session = Depends(get_db)) -> VendaOut:
    try:
        return VendaService(db).create(1, data)
    except AppError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc


@router.post("/{venda_id}/cancelar", response_model=VendaOut)
def cancel_venda(venda_id: int, db: Session = Depends(get_db)) -> VendaOut:
    try:
        return VendaService(db).cancel(venda_id)
    except AppError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc
