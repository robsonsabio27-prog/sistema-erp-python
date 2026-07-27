from typing import Optional

from pydantic import BaseModel, Field


class CategoriaBase(BaseModel):
    nome: str = Field(min_length=1)


class CategoriaCreate(CategoriaBase):
    pass


class CategoriaUpdate(CategoriaBase):
    nome: Optional[str] = None


class CategoriaOut(CategoriaBase):
    id: int

    class Config:
        from_attributes = True
