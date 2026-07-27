from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.exceptions import AppError
from app.schemas.categoria import CategoriaCreate, CategoriaOut, CategoriaUpdate
from app.services.categoria_service import CategoriaService

router = APIRouter(prefix="/categorias", tags=["categorias"])


@router.get("", response_model=list[CategoriaOut])
def list_categorias(db: Session = Depends(get_db)) -> list[CategoriaOut]:
    return CategoriaService(db).list()


@router.get("/{categoria_id}", response_model=CategoriaOut)
def get_categoria(categoria_id: int, db: Session = Depends(get_db)) -> CategoriaOut:
    try:
        return CategoriaService(db).get(categoria_id)
    except AppError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc


@router.post("", response_model=CategoriaOut, status_code=status.HTTP_201_CREATED)
def create_categoria(data: CategoriaCreate, db: Session = Depends(get_db)) -> CategoriaOut:
    try:
        return CategoriaService(db).create(data)
    except AppError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc


@router.put("/{categoria_id}", response_model=CategoriaOut)
def update_categoria(categoria_id: int, data: CategoriaUpdate, db: Session = Depends(get_db)) -> CategoriaOut:
    try:
        return CategoriaService(db).update(categoria_id, data)
    except AppError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc


@router.delete("/{categoria_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_categoria(categoria_id: int, db: Session = Depends(get_db)) -> None:
    try:
        CategoriaService(db).delete(categoria_id)
    except AppError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc
