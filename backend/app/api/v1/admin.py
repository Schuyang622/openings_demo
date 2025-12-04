"""
API路由 - 管理员机会管理
目的：处理管理员对机会的审核和管理操作
功能：
  - 查看所有机会（含待审核）
  - 更新机会信息
  - 删除机会
  - 批准机会
  - 拒绝机会
"""
from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, status, Request
from sqlalchemy.orm import Session
from app.core import get_db
from app.schemas import (
    OpeningUpdate,
    OpeningResponse,
    OpeningListResponse,
    OpeningFilter,
    OpeningApprove,
    OpeningReject,
    ResponseModel,
    MessageResponse
)
from app.crud import opening as opening_crud
from app.crud import statistics as statistics_crud
from app.api.deps import get_current_admin_user, get_client_ip
from app.models import User
import math

router = APIRouter()


@router.get("", response_model=ResponseModel[OpeningListResponse], summary="获取所有机会列表（管理员）")
def get_all_openings(
    type: Optional[str] = None,
    location: Optional[str] = None,
    research_field: Optional[str] = None,
    funding_stage: Optional[str] = None,
    status: Optional[str] = None,
    search: Optional[str] = None,
    page: int = 1,
    page_size: int = 15,
    sort_by: str = "created_at",
    sort_order: str = "desc",
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin_user)
):
    """
    获取所有机会列表（管理员）
    
    核心功能：管理员可以查看所有状态的机会
    执行步骤：
      1. 验证管理员权限
      2. 构建筛选参数（包含状态筛选）
      3. 查询数据库
      4. 返回结果
    
    参数说明：
      type: 机会类型筛选
      location: 地点筛选
      research_field: 研究领域筛选
      funding_stage: 融资轮次筛选
      status: 状态筛选（pending/approved/rejected/expired）
      search: 搜索关键词
      page: 页码
      page_size: 每页数量
      sort_by: 排序字段
      sort_order: 排序方向
      db: 数据库会话
      current_admin: 当前管理员用户
    
    Return: 包含机会列表和分页信息的响应模型
    """
    # 构建筛选参数
    filter_params = OpeningFilter(
        type=type,
        location=location,
        research_field=research_field,
        funding_stage=funding_stage,
        status=status,
        search=search,
        page=page,
        page_size=page_size,
        sort_by=sort_by,
        sort_order=sort_order
    )
    
    # 查询数据（管理员可以看到所有状态）
    openings, total = opening_crud.get_openings(
        db,
        filter_params,
        status_filter=None  # 不限制状态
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


@router.get("/{opening_id}", response_model=ResponseModel[OpeningResponse], summary="获取机会详情（管理员）")
def get_opening_detail_admin(
    opening_id: int,
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin_user)
):
    """
    获取机会详情（管理员）
    
    核心功能：管理员可以查看任何状态的机会详情
    
    参数说明：
      opening_id: 机会ID
      db: 数据库会话
      current_admin: 当前管理员用户
    
    Return: 包含机会详情的响应模型
    """
    opening = opening_crud.get_opening_by_id(db, opening_id)
    
    if not opening:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="机会不存在"
        )
    
    return ResponseModel(
        code=200,
        message="获取成功",
        data=opening
    )


@router.put("/{opening_id}", response_model=ResponseModel[OpeningResponse], summary="更新机会信息")
def update_opening(
    opening_id: int,
    opening_update: OpeningUpdate,
    request: Request,
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin_user)
):
    """
    更新机会信息
    
    核心功能：管理员编辑机会的详细信息
    执行步骤：
      1. 验证管理员权限
      2. 查询机会是否存在
      3. 更新机会信息
      4. 记录审计日志
      5. 返回更新后的机会
    
    参数说明：
      opening_id: 机会ID
      opening_update: 要更新的字段
      request: 请求对象
      db: 数据库会话
      current_admin: 当前管理员用户
    
    Return: 包含更新后机会信息的响应模型
    """
    # 更新机会
    opening = opening_crud.update_opening(db, opening_id, opening_update)
    
    if not opening:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="机会不存在"
        )
    
    # 记录审计日志
    ip_address = get_client_ip(request)
    statistics_crud.create_audit_log(
        db,
        user_id=current_admin.id,
        action="update",
        resource_type="opening",
        resource_id=opening_id,
        details=opening_update.model_dump(exclude_unset=True),
        ip_address=ip_address
    )
    
    return ResponseModel(
        code=200,
        message="更新成功",
        data=opening
    )


@router.delete("/{opening_id}", response_model=ResponseModel[MessageResponse], summary="删除机会")
def delete_opening(
    opening_id: int,
    request: Request,
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin_user)
):
    """
    删除机会
    
    核心功能：管理员删除机会记录
    执行步骤：
      1. 验证管理员权限
      2. 删除机会
      3. 记录审计日志
      4. 返回成功响应
    
    参数说明：
      opening_id: 机会ID
      request: 请求对象
      db: 数据库会话
      current_admin: 当前管理员用户
    
    Return: 成功消息响应
    """
    # 删除机会
    success = opening_crud.delete_opening(db, opening_id)
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="机会不存在"
        )
    
    # 记录审计日志
    ip_address = get_client_ip(request)
    statistics_crud.create_audit_log(
        db,
        user_id=current_admin.id,
        action="delete",
        resource_type="opening",
        resource_id=opening_id,
        details=None,
        ip_address=ip_address
    )
    
    return ResponseModel(
        code=200,
        message="删除成功",
        data=MessageResponse(message="机会已删除")
    )


@router.post("/{opening_id}/approve", response_model=ResponseModel[OpeningResponse], summary="批准机会")
def approve_opening(
    opening_id: int,
    request: Request,
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin_user)
):
    """
    批准机会
    
    核心功能：管理员审核通过机会
    执行步骤：
      1. 验证管理员权限
      2. 批准机会
      3. 记录审计日志
      4. 返回更新后的机会
    
    参数说明：
      opening_id: 机会ID
      request: 请求对象
      db: 数据库会话
      current_admin: 当前管理员用户
    
    Return: 包含更新后机会信息的响应模型
    """
    # 批准机会
    opening = opening_crud.approve_opening(db, opening_id, current_admin.id)
    
    if not opening:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="机会不存在"
        )
    
    # 记录审计日志
    ip_address = get_client_ip(request)
    statistics_crud.create_audit_log(
        db,
        user_id=current_admin.id,
        action="approve",
        resource_type="opening",
        resource_id=opening_id,
        details={"position_title": opening.position_title, "company_name": opening.company_name},
        ip_address=ip_address
    )
    
    return ResponseModel(
        code=200,
        message="批准成功",
        data=opening
    )


@router.post("/{opening_id}/reject", response_model=ResponseModel[OpeningResponse], summary="拒绝机会")
def reject_opening(
    opening_id: int,
    reject_data: OpeningReject,
    request: Request,
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin_user)
):
    """
    拒绝机会
    
    核心功能：管理员审核拒绝机会
    执行步骤：
      1. 验证管理员权限
      2. 拒绝机会（附带拒绝原因）
      3. 记录审计日志
      4. 返回更新后的机会
    
    参数说明：
      opening_id: 机会ID
      reject_data: 拒绝数据（包含原因）
      request: 请求对象
      db: 数据库会话
      current_admin: 当前管理员用户
    
    Return: 包含更新后机会信息的响应模型
    """
    # 拒绝机会
    opening = opening_crud.reject_opening(
        db,
        opening_id,
        current_admin.id,
        reject_data.reason
    )
    
    if not opening:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="机会不存在"
        )
    
    # 记录审计日志
    ip_address = get_client_ip(request)
    statistics_crud.create_audit_log(
        db,
        user_id=current_admin.id,
        action="reject",
        resource_type="opening",
        resource_id=opening_id,
        details={
            "position_title": opening.position_title,
            "company_name": opening.company_name,
            "reason": reject_data.reason
        },
        ip_address=ip_address
    )
    
    return ResponseModel(
        code=200,
        message="拒绝成功",
        data=opening
    )

