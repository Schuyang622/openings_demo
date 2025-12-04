"""
API路由 - 统计数据管理
目的：处理数据监控和统计查询
功能：
  - 获取仪表盘统计
  - 获取单个机会统计
  - 获取每日统计数据
  - 获取审计日志
"""
from typing import Optional, List
from datetime import date, datetime, timedelta
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from app.core import get_db
from app.schemas import (
    DashboardStats,
    OpeningStats,
    DailyStatistics,
    AuditLogResponse,
    ResponseModel
)
from app.crud import statistics as statistics_crud
from app.crud import opening as opening_crud
from app.api.deps import get_current_admin_user
from app.models import User

router = APIRouter()


@router.get("/dashboard", response_model=ResponseModel[DashboardStats], summary="获取仪表盘统计（管理员）")
def get_admin_dashboard_stats(
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin_user)
):
    """
    获取仪表盘统计数据（管理员版本）
    
    核心功能：提供管理后台的统计数据概览
    
    参数说明：
      db: 数据库会话
      current_admin: 当前管理员用户
    
    Return: 包含统计数据的响应模型
    """
    stats = statistics_crud.get_dashboard_stats(db)
    
    return ResponseModel(
        code=200,
        message="获取成功",
        data=DashboardStats(**stats)
    )


@router.get("/opening/{opening_id}", response_model=ResponseModel[OpeningStats], summary="获取单个机会统计")
def get_opening_statistics(
    opening_id: int,
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin_user)
):
    """
    获取单个机会的统计数据
    
    核心功能：监控单个机会的浏览和点击效果
    执行步骤：
      1. 验证管理员权限
      2. 验证机会是否存在
      3. 查询统计数据
      4. 返回结果
    
    参数说明：
      opening_id: 机会ID
      db: 数据库会话
      current_admin: 当前管理员用户
    
    Return: 包含机会统计数据的响应模型
    """
    # 验证机会是否存在
    opening = opening_crud.get_opening_by_id(db, opening_id)
    if not opening:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="机会不存在"
        )
    
    # 获取统计数据
    stats = statistics_crud.get_opening_stats(db, opening_id)
    
    return ResponseModel(
        code=200,
        message="获取成功",
        data=OpeningStats(**stats)
    )


@router.get("/daily", response_model=ResponseModel[List[DailyStatistics]], summary="获取每日统计数据")
def get_daily_statistics(
    start_date: Optional[date] = Query(None, description="开始日期"),
    end_date: Optional[date] = Query(None, description="结束日期"),
    days: int = Query(30, ge=1, le=365, description="最近天数"),
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin_user)
):
    """
    获取每日统计数据
    
    核心功能：查询指定时间范围的每日统计
    执行步骤：
      1. 验证管理员权限
      2. 确定查询日期范围
      3. 查询统计数据
      4. 返回结果
    
    参数说明：
      start_date: 开始日期（可选）
      end_date: 结束日期（可选）
      days: 最近天数（默认30天，如果未指定日期范围）
      db: 数据库会话
      current_admin: 当前管理员用户
    
    Return: 包含每日统计数据列表的响应模型
    """
    # 如果未指定日期范围，使用最近N天
    if not start_date or not end_date:
        end_date = date.today()
        start_date = end_date - timedelta(days=days - 1)
    
    # 查询统计数据
    statistics = statistics_crud.get_daily_statistics(db, start_date, end_date)
    
    return ResponseModel(
        code=200,
        message="获取成功",
        data=statistics
    )


@router.post("/daily/update", response_model=ResponseModel[DailyStatistics], summary="更新每日统计")
def update_daily_statistics(
    target_date: Optional[date] = Query(None, description="目标日期（默认今天）"),
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin_user)
):
    """
    更新每日统计数据
    
    核心功能：手动触发统计数据的计算和更新
    执行步骤：
      1. 验证管理员权限
      2. 确定目标日期
      3. 计算统计数据
      4. 更新或创建记录
      5. 返回结果
    
    参数说明：
      target_date: 目标日期（默认今天）
      db: 数据库会话
      current_admin: 当前管理员用户
    
    Return: 包含统计数据的响应模型
    """
    if not target_date:
        target_date = date.today()
    
    # 更新统计
    stat = statistics_crud.update_daily_statistics(db, target_date)
    
    return ResponseModel(
        code=200,
        message="更新成功",
        data=stat
    )


@router.get("/audit-logs", response_model=ResponseModel[List[AuditLogResponse]], summary="获取审计日志")
def get_audit_logs(
    user_id: Optional[int] = Query(None, description="用户ID筛选"),
    resource_type: Optional[str] = Query(None, description="资源类型筛选"),
    limit: int = Query(100, ge=1, le=500, description="返回数量限制"),
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin_user)
):
    """
    获取审计日志
    
    核心功能：查询系统操作日志
    执行步骤：
      1. 验证管理员权限
      2. 应用筛选条件
      3. 查询日志
      4. 返回结果
    
    参数说明：
      user_id: 用户ID筛选（可选）
      resource_type: 资源类型筛选（可选）
      limit: 返回数量限制
      db: 数据库会话
      current_admin: 当前管理员用户
    
    Return: 包含审计日志列表的响应模型
    """
    logs = statistics_crud.get_audit_logs(
        db,
        user_id=user_id,
        resource_type=resource_type,
        limit=limit
    )
    
    return ResponseModel(
        code=200,
        message="获取成功",
        data=logs
    )

