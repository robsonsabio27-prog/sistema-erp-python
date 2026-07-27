from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.exceptions import AppError
from app.schemas.estoque import EstoqueCreate, EstoqueOut, EstoqueUpdate
from app.services.estoque_service import EstoqueService

router = APIRouter(prefix="/estoque", tags=["estoque"])


@router.get("", response_model=list[EstoqueOut])
def list_estoque(db: Session = Depends(get_db)) -> list[EstoqueOut]:
    return EstoqueService(db).repo.list()


@router.get("/{produto_id}", response_model=EstoqueOut)
def get_estoque(produto_id: int, db: Session = Depends(get_db)) -> EstoqueOut:
    try:
        return EstoqueService(db).get(produto_id)
    except AppError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc


@router.post("", response_model=EstoqueOut, status_code=status.HTTP_201_CREATED)
def create_estoque(data: EstoqueCreate, db: Session = Depends(get_db)) -> EstoqueOut:
    try:
        return EstoqueService(db).create(data)
    except AppError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc


@router.patch("/{produto_id}", response_model=EstoqueOut)
def update_estoque(produto_id: int, data: EstoqueUpdate, db: Session = Depends(get_db)) -> EstoqueOut:
    try:
        return EstoqueService(db).update(produto_id, data)
    except AppError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc
