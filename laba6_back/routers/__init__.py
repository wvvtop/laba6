from fastapi import APIRouter
from .CategoryRouter import router as category_router
from .PostRouter import router as post_router

router = APIRouter()


router.include_router(category_router)
router.include_router(post_router)