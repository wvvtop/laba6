from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from crud import CategoryCrud
from database import get_session
from models import Category
from schemas.CategorySchema import CategoryCreate, CategoryOut, CategoryUpdate

router = APIRouter()

@router.post("/categories", response_model=CategoryOut)
def create_category(
    session: Annotated[Session, Depends(get_session)],
    data: CategoryCreate
):
    category = CategoryCrud.create_category(session, data)
    if not category:
         raise HTTPException(
            status_code=400,
            detail=f"Категория с именем '{data.name}' уже существует"
        )
    return category


@router.get("/categories", response_model=list[CategoryOut])
def list_categories(session: Annotated[Session, Depends(get_session)]):
    return CategoryCrud.get_all_categories(session)


@router.get("/categories/{category_id}", response_model=CategoryOut)
def get_category(
    category_id: int, 
    session: Annotated[Session, Depends(get_session)]
):
    category = CategoryCrud.get_category(session, category_id)
    if not category:
        raise HTTPException(404, "Category not found")
    return category


@router.put("/categories/{category_id}", response_model=CategoryOut)
def update_category(
    category_id: int, 
    data: CategoryUpdate, 
    session: Annotated[Session, Depends(get_session)]
):
    category = CategoryCrud.update_category(session, category_id, data)

    if not category:
        raise HTTPException(404, "Category not found")
    return category


@router.delete("/categories/{category_id}", status_code=200)
def delete_category(
    category_id: int, 
    session: Annotated[Session, Depends(get_session)]
):
    category, err = CategoryCrud.delete_category(session, category_id)

    if err:
        if err == "Category not found":
            raise HTTPException(status_code=404, detail="Category not found")
        elif err == "Category has posts":
            raise HTTPException(status_code=400, detail="Category not found")
        else:
            raise HTTPException(status_code=400, detail=err)
        
    return {"message": "Category deleted"}