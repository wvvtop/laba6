from sqlalchemy.orm import Session

from models import Category, Post
from schemas.CategorySchema import CategoryCreate, CategoryUpdate

def create_category(session: Session, category_create: CategoryCreate):
    existing_category = session.query(Category).filter(
        Category.name == category_create.name
    ).first()

    if existing_category:
        return None

    category = Category(name=category_create.name)
    
    session.add(category)
    session.commit()
    session.refresh(category)

    return category

def get_all_categories(session: Session):
    return session.query(Category).all()

def get_category(session: Session, id: int):
    category = session.get(Category, id)
    return category

def update_category(session: Session, id: int, categoryUpdate: CategoryUpdate):
    category = session.get(Category, id)
    
    if not category:
        return None
    
    if categoryUpdate.name is not None:
        category.name = categoryUpdate.name
    session.commit()
    session.refresh(category)

    return category

def delete_category(session: Session, id: int):
    category = session.get(Category, id)
    posts = session.query(Post).filter(Post.category_id == category.id).first()
    if posts:
        return False, "Category has posts"
    elif not category:
        return False, "Category not found"
    session.delete(category)
    session.commit()

    return True, ""
    
