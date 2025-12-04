"""API路由初始化"""
from fastapi import APIRouter
from .v1 import api_router as v1_router

# 创建主API路由器
api_router = APIRouter()

# 注册v1版本路由
api_router.include_router(v1_router, prefix="/v1")

