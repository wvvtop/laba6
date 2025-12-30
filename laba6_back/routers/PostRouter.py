from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select
from sqlalchemy.orm import Session
from crud import PostCrud
from database import get_session
from models import Category, Post
from schemas.PostSchema import PostCreate, PostOut, PostUpdate
from slugify import slugify


router = APIRouter()

@router.post("/posts", response_model=PostOut)
def create_post(
    data: PostCreate, 
    session: Annotated[Session, Depends(get_session)]
):
    post = PostCrud.create_post(session, data)
    if not post:
        raise HTTPException(400, "Category does not exist")
    return post


@router.get("/posts", response_model=list[PostOut])
def list_posts(
    session: Annotated[Session, Depends(get_session)],
    search: str | None = Query(default=None),
):
    posts = PostCrud.get_all_posts(session, search)
    return posts

@router.get("/posts/{slug}", response_model=PostOut)
def get_post(
    session: Annotated[Session, Depends(get_session)],
    slug: str
):
    post = PostCrud.get_post(session, slug)
    if not post:
        raise HTTPException(404, "Post not found")
    return post


@router.put("/posts/{slug}", response_model=PostOut)
def update_post(
    slug: str, 
    data: PostUpdate,
    session: Annotated[Session, Depends(get_session)],
):
    post, err = PostCrud.update_post(session, data, slug)
    
    if err:
        if "Post not found" in err:
            raise HTTPException(404, "Post not found")
        elif "Category does not exist" in err:
            raise HTTPException(400, "Category does not exist")
        else:
            raise HTTPException(400, err)

    return post


@router.delete("/posts/{slug}")
def delete_post(
    session: Annotated[Session, Depends(get_session)],
    slug: str
):
    post = PostCrud.delete_post(session, slug)
    if not post:
        raise HTTPException(404, "Post not found")
    return {"message": "Post deleted"}