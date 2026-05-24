from fastapi import APIRouter

from app.api.routers.admin import router as admin_router
from app.api.routers.items import router as items_router
from app.api.routers.users import router as users_router

router = APIRouter()

router.include_router(admin_router)
router.include_router(users_router)
router.include_router(items_router)
