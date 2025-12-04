# ============================================
# Openings Platform API 测试文件
# 用途：测试API端点是否正常工作
# 使用方法：pip install httpx pytest
#          pytest test_api.py -v
# ============================================

import pytest
from httpx import AsyncClient
from main import app


@pytest.mark.asyncio
async def test_health_check():
    """测试健康检查端点"""
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"


@pytest.mark.asyncio
async def test_root():
    """测试根路径"""
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert "message" in data


@pytest.mark.asyncio
async def test_openings_stats():
    """测试获取统计数据"""
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.get("/api/v1/openings/stats")
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert "data" in data

