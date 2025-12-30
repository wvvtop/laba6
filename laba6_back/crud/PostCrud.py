from fastapi import Query
from slugify import slugify
from sqlalchemy import select
from sqlalchemy.orm import Session
from models import Category, Post
from schemas.PostSchema import PostCreate, PostUpdate


def create_post(session: Session, create_post: PostCreate):
    # Проверяем категорию
    category = session.get(Category, create_post.category_id)
    if not category:
        return None
    slug = slugify(create_post.name)
    post = Post(
        name=create_post.name,
        slug=slug,
        content=create_post.content,
        image_url=create_post.image_url,
        category_id=create_post.category_id
    )
    session.add(post)
    session.commit()
    session.refresh(post)

    return post

def get_all_posts(session: Session, search: str | None = Query(default=None)):
    stmt = select(Post)
    if search:
        stmt = stmt.where(Post.name.ilike(f"%{search}%"))
    posts = session.execute(stmt).scalars().all()

    return posts

def get_post(session: Session, slug: str):
    post = session.query(Post).filter(Post.slug == slug).first()
    if not post:
        return None
    
    return post

def update_post(session: Session, updated_post: PostUpdate, slug: str):
    post = session.query(Post).filter(Post.slug == slug).first()
    if not post:
        return None, "Post not found"
    
    if updated_post.name is not None:
        post.name = updated_post.name
        post.slug = slugify(updated_post.name)

    if updated_post.content is not None:
        post.content = updated_post.content
    if updated_post.image_url is not None:
        post.image_url = updated_post.image_url
    if updated_post.category_id is not None:
        category = session.get(Category, updated_post.category_id)
        if not category:
            return None, "Category does not exist"
        post.category_id = updated_post.category_id
    
    session.commit()
    session.refresh(post)

    return post, None

def delete_post(session: Session, slug: str):
    post = session.query(Post).filter(Post.slug == slug).first()
    if not post:
        return False
    session.delete(post)
    session.commit()

    return True