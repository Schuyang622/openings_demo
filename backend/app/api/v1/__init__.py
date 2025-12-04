"""API v1路由初始化"""
from fastapi import APIRouter
from .users import router as users_router
from .openings import router as openings_router
from .admin import router as admin_router
from .statistics import router as statistics_router

# 创建v1路由器
api_router = APIRouter()

# 注册子路由
api_router.include_router(users_router, prefix="/auth", tags=["用户认证"])
api_router.include_router(openings_router, prefix="/openings", tags=["机会管理"])
api_router.include_router(admin_router, prefix="/admin/openings", tags=["管理员-机会管理"])
api_router.include_router(statistics_router, prefix="/admin/statistics", tags=["管理员-数据统计"])

