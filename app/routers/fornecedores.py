from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.exceptions import AppError
from app.schemas.fornecedor import FornecedorCreate, FornecedorOut, FornecedorUpdate
from app.services.fornecedor_service import FornecedorService

router = APIRouter(prefix="/fornecedores", tags=["fornecedores"])


@router.get("", response_model=list[FornecedorOut])
def list_fornecedores(db: Session = Depends(get_db)) -> list[FornecedorOut]:
    return FornecedorService(db).list()


@router.get("/{fornecedor_id}", response_model=FornecedorOut)
def get_fornecedor(fornecedor_id: int, db: Session = Depends(get_db)) -> FornecedorOut:
    try:
        return FornecedorService(db).get(fornecedor_id)
    except AppError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc


@router.post("", response_model=FornecedorOut, status_code=status.HTTP_201_CREATED)
def create_fornecedor(data: FornecedorCreate, db: Session = Depends(get_db)) -> FornecedorOut:
    try:
        return FornecedorService(db).create(data)
    except AppError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc


@router.put("/{fornecedor_id}", response_model=FornecedorOut)
def update_fornecedor(fornecedor_id: int, data: FornecedorUpdate, db: Session = Depends(get_db)) -> FornecedorOut:
    try:
        return FornecedorService(db).update(fornecedor_id, data)
    except AppError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc


@router.delete("/{fornecedor_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_fornecedor(fornecedor_id: int, db: Session = Depends(get_db)) -> None:
    try:
        FornecedorService(db).delete(fornecedor_id)
    except AppError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc
