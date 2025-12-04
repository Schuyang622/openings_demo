"""
API路由 - 机会管理（用户侧）
目的：处理机会的查询、浏览、点击和提交
功能：
  - 机会列表查询（支持筛选和分页）
  - 机会详情查看
  - 记录浏览行为
  - 记录点击行为
  - 提交新机会
"""
from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, status, Request
from sqlalchemy.orm import Session
from app.core import get_db
from app.schemas import (
    OpeningCreate,
    OpeningResponse,
    OpeningListResponse,
    OpeningListItem,
    OpeningFilter,
    ResponseModel,
    ViewRecord,
    ClickRecord,
    DashboardStats
)
from app.crud import opening as opening_crud
from app.crud import statistics as statistics_crud
from app.api.deps import get_current_user, get_current_active_user, get_client_ip
from app.models import User, OpeningStatus
import math

router = APIRouter()


@router.get("/stats", response_model=ResponseModel[DashboardStats], summary="获取仪表盘统计")
def get_dashboard_statistics(
    db: Session = Depends(get_db)
):
    """
    获取仪表盘统计数据
    
    核心功能：返回首页展示的实时统计信息
    
    参数说明：
      db: 数据库会话
    
    Return: 包含统计数据的响应模型
    """
    stats = statistics_crud.get_dashboard_stats(db)
    
    return ResponseModel(
        code=200,
        message="获取成功",
        data=DashboardStats(**stats)
    )


@router.get("", response_model=ResponseModel[OpeningListResponse], summary="获取机会列表")
def get_openings(
    type: Optional[str] = None,
    location: Optional[str] = None,
    research_field: Optional[str] = None,
    funding_stage: Optional[str] = None,
    search: Optional[str] = None,
    page: int = 1,
    page_size: int = 15,
    sort_by: str = "created_at",
    sort_order: str = "desc",
    db: Session = Depends(get_db)
):
    """
    获取机会列表
    
    核心功能：支持筛选、搜索、排序和分页的机会列表查询
    执行步骤：
      1. 构建筛选参数
      2. 查询数据库获取机会列表和总数
      3. 计算分页信息
      4. 返回结果
    
    参数说明：
      type: 机会类型筛选
      location: 地点筛选
      research_field: 研究领域筛选
      funding_stage: 融资轮次筛选
      search: 搜索关键词
      page: 页码
      page_size: 每页数量
      sort_by: 排序字段
      sort_order: 排序方向
      db: 数据库会话
    
    Return: 包含机会列表和分页信息的响应模型
    """
    # 构建筛选参数
    filter_params = OpeningFilter(
        type=type,
        location=location,
        research_field=research_field,
        funding_stage=funding_stage,
        search=search,
        page=page,
        page_size=page_size,
        sort_by=sort_by,
        sort_order=sort_order
    )
    
    # 查询数据（只返回已批准的机会）
    openings, total = opening_crud.get_openings(
        db,
        filter_params,
        status_filter=OpeningStatus.approved
    )
    
    # 计算总页数
    total_pages = math.ceil(total / page_size) if total > 0 else 0
    
    return ResponseModel(
        code=200,
        message="获取成功",
        data=OpeningListResponse(
            items=openings,
            total=total,
            page=page,
            page_size=page_size,
            total_pages=total_pages
        )
    )


@router.get("/{opening_id}", response_model=ResponseModel[OpeningResponse], summary="获取机会详情")
def get_opening_detail(
    opening_id: int,
    db: Session = Depends(get_db)
):
    """
    获取机会详情
    
    核心功能：返回单个机会的完整信息
    
    参数说明：
      opening_id: 机会ID
      db: 数据库会话
    
    Return: 包含机会详情的响应模型
    """
    opening = opening_crud.get_opening_by_id(db, opening_id)
    
    if not opening:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="机会不存在"
        )
    
    # 只有已批准的机会才能被普通用户查看
    if opening.status != OpeningStatus.approved:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="机会不存在或未通过审核"
        )
    
    return ResponseModel(
        code=200,
        message="获取成功",
        data=opening
    )


@router.post("/{opening_id}/view", response_model=ResponseModel, summary="记录机会浏览")
def record_opening_view(
    opening_id: int,
    request: Request,
    db: Session = Depends(get_db),
    current_user: Optional[User] = Depends(get_current_user)
):
    """
    记录机会浏览
    
    核心功能：记录用户浏览机会的行为
    执行步骤：
      1. 验证机会是否存在
      2. 获取客户端信息（IP、User-Agent）
      3. 记录浏览行为
      4. 返回成功响应
    
    参数说明：
      opening_id: 机会ID
      request: 请求对象
      db: 数据库会话
      current_user: 当前用户（可选）
    
    Return: 成功响应
    """
    # 验证机会是否存在
    opening = opening_crud.get_opening_by_id(db, opening_id)
    if not opening:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="机会不存在"
        )
    
    # 获取客户端信息
    ip_address = get_client_ip(request)
    user_agent = request.headers.get("User-Agent")
    user_id = current_user.id if current_user else None
    
    # 记录浏览
    statistics_crud.record_view(
        db,
        opening_id=opening_id,
        user_id=user_id,
        ip_address=ip_address,
        user_agent=user_agent
    )
    
    return ResponseModel(
        code=200,
        message="记录成功",
        data=None
    )


@router.post("/{opening_id}/click", response_model=ResponseModel, summary="记录Apply按钮点击")
def record_opening_click(
    opening_id: int,
    request: Request,
    db: Session = Depends(get_db),
    current_user: Optional[User] = Depends(get_current_user)
):
    """
    记录Apply按钮点击
    
    核心功能：记录用户点击Apply按钮的行为
    执行步骤：
      1. 验证机会是否存在
      2. 获取客户端IP
      3. 记录点击行为
      4. 返回成功响应
    
    参数说明：
      opening_id: 机会ID
      request: 请求对象
      db: 数据库会话
      current_user: 当前用户（可选）
    
    Return: 成功响应
    """
    # 验证机会是否存在
    opening = opening_crud.get_opening_by_id(db, opening_id)
    if not opening:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="机会不存在"
        )
    
    # 获取客户端IP
    ip_address = get_client_ip(request)
    user_id = current_user.id if current_user else None
    
    # 记录点击
    statistics_crud.record_click(
        db,
        opening_id=opening_id,
        user_id=user_id,
        ip_address=ip_address
    )
    
    return ResponseModel(
        code=200,
        message="记录成功",
        data=None
    )


@router.post("/submit", response_model=ResponseModel[OpeningResponse], summary="提交新机会")
def submit_opening(
    opening_in: OpeningCreate,
    request: Request,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    提交新机会
    
    核心功能：用户提交机会信息待审核
    执行步骤：
      1. 验证用户已登录
      2. 创建机会（状态为pending）
      3. 记录审计日志
      4. 返回创建的机会信息
    
    参数说明：
      opening_in: 机会创建数据
      request: 请求对象
      db: 数据库会话
      current_user: 当前登录用户
    
    Return: 包含创建的机会信息的响应模型
    """
    # 创建机会
    opening = opening_crud.create_opening(db, opening_in, current_user.id)
    
    # 记录审计日志
    ip_address = get_client_ip(request)
    statistics_crud.create_audit_log(
        db,
        user_id=current_user.id,
        action="create",
        resource_type="opening",
        resource_id=opening.id,
        details={"position_title": opening.position_title, "company_name": opening.company_name},
        ip_address=ip_address
    )
    
    return ResponseModel(
        code=200,
        message="提交成功，等待审核",
        data=opening
    )

