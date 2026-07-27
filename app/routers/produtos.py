from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.exceptions import AppError
from app.schemas.produto import ProdutoCreate, ProdutoOut, ProdutoUpdate
from app.services.produto_service import ProdutoService

router = APIRouter(prefix="/produtos", tags=["produtos"])


@router.get("", response_model=list[ProdutoOut])
def list_produtos(db: Session = Depends(get_db)) -> list[ProdutoOut]:
    return ProdutoService(db).list()


@router.get("/{produto_id}", response_model=ProdutoOut)
def get_produto(produto_id: int, db: Session = Depends(get_db)) -> ProdutoOut:
    try:
        return ProdutoService(db).get(produto_id)
    except AppError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc


@router.post("", response_model=ProdutoOut, status_code=status.HTTP_201_CREATED)
def create_produto(data: ProdutoCreate, db: Session = Depends(get_db)) -> ProdutoOut:
    try:
        return ProdutoService(db).create(data)
    except AppError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc


@router.put("/{produto_id}", response_model=ProdutoOut)
def update_produto(produto_id: int, data: ProdutoUpdate, db: Session = Depends(get_db)) -> ProdutoOut:
    try:
        return ProdutoService(db).update(produto_id, data)
    except AppError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc


@router.delete("/{produto_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_produto(produto_id: int, db: Session = Depends(get_db)) -> None:
    try:
        ProdutoService(db).delete(produto_id)
    except AppError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc
