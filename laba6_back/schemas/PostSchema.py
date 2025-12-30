from typing import Optional
from pydantic import BaseModel


class PostCreate(BaseModel):
    name: str
    content: str
    image_url: Optional[str] = None
    category_id: int


class PostUpdate(BaseModel):
    name: Optional[str] = None
    content: Optional[str] = None
    image_url: Optional[str] = None
    category_id: Optional[int] = None


class PostOut(BaseModel):
    id: int
    name: str
    slug: str
    content: str
    image_url: Optional[str]
    category_id: int