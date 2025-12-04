"""
Pydantic Schemas - 机会相关
目的：定义机会信息的API数据模型
功能：数据验证、序列化和文档生成
"""
from typing import Optional, List
from datetime import datetime
from pydantic import BaseModel, EmailStr, Field, HttpUrl
from app.models.opening import OpeningType, OpeningStatus
from .user import UserBrief


class OpeningBase(BaseModel):
    """机会基础模型"""
    position_title: str = Field(..., max_length=200, description="职位名称")
    company_name: str = Field(..., max_length=200, description="公司/机构名称")
    type: OpeningType = Field(..., description="机会类型")
    location: str = Field(..., max_length=200, description="工作地点")
    remote_allowed: bool = Field(False, description="是否支持远程")
    description: str = Field(..., max_length=2000, description="机会描述")
    requirements: Optional[str] = Field(None, description="职位要求")
    submission_email: EmailStr = Field(..., description="投递邮箱")
    apply_url: Optional[str] = Field(None, max_length=500, description="申请链接")
    source_platform: Optional[str] = Field(None, max_length=50, description="来源平台")
    author_company_page: Optional[str] = Field(None, max_length=500, description="发布者公司/个人主页")
    tags: Optional[List[str]] = Field(None, description="标签数组")
    research_field: Optional[str] = Field(None, max_length=100, description="研究领域")
    funding_stage: Optional[str] = Field(None, max_length=50, description="融资轮次")


class OpeningCreate(OpeningBase):
    """
    机会创建模型
    
    目的：用于提交新机会
    参数说明：继承自OpeningBase，包含所有必填和可选字段
    """
    pass


class OpeningUpdate(BaseModel):
    """
    机会更新模型
    
    目的：用于更新机会信息
    参数说明：所有字段均为可选，只更新提供的字段
    """
    position_title: Optional[str] = Field(None, max_length=200)
    company_name: Optional[str] = Field(None, max_length=200)
    type: Optional[OpeningType] = None
    location: Optional[str] = Field(None, max_length=200)
    remote_allowed: Optional[bool] = None
    description: Optional[str] = Field(None, max_length=2000)
    requirements: Optional[str] = None
    submission_email: Optional[EmailStr] = None
    apply_url: Optional[str] = Field(None, max_length=500)
    source_platform: Optional[str] = Field(None, max_length=50)
    author_company_page: Optional[str] = Field(None, max_length=500)
    tags: Optional[List[str]] = None
    research_field: Optional[str] = Field(None, max_length=100)
    funding_stage: Optional[str] = Field(None, max_length=50)
    expires_at: Optional[datetime] = None


class OpeningResponse(OpeningBase):
    """
    机会响应模型
    
    目的：用于API返回机会完整信息
    Return: 包含机会所有字段和关联的用户信息
    """
    id: int
    status: OpeningStatus
    reject_reason: Optional[str]
    reviewed_at: Optional[datetime]
    view_count: int
    click_count: int
    created_at: datetime
    updated_at: datetime
    expires_at: Optional[datetime]
    author: UserBrief
    
    class Config:
        from_attributes = True


class OpeningListItem(BaseModel):
    """
    机会列表项模型
    
    目的：用于列表展示，只包含必要字段以提高性能
    Return: 机会的简要信息
    """
    id: int
    position_title: str
    company_name: str
    type: OpeningType
    location: str
    description: str
    submission_email: str
    tags: Optional[List[str]]
    view_count: int
    created_at: datetime
    author: UserBrief
    source_platform: Optional[str]
    apply_url: Optional[str]
    
    class Config:
        from_attributes = True


class OpeningFilter(BaseModel):
    """
    机会筛选模型
    
    目的：用于列表查询的筛选参数
    参数说明：
      - type: 机会类型筛选
      - location: 地点筛选（模糊匹配）
      - research_field: 研究领域筛选
      - funding_stage: 融资轮次筛选
      - search: 搜索关键词（匹配标题、公司名、描述）
      - status: 状态筛选（仅管理员可用）
      - page: 页码（从1开始）
      - page_size: 每页数量
      - sort_by: 排序字段
      - sort_order: 排序方向（asc/desc）
    """
    type: Optional[OpeningType] = None
    location: Optional[str] = None
    research_field: Optional[str] = None
    funding_stage: Optional[str] = None
    search: Optional[str] = None
    status: Optional[OpeningStatus] = None
    page: int = Field(1, ge=1, description="页码")
    page_size: int = Field(15, ge=1, le=100, description="每页数量")
    sort_by: str = Field("created_at", description="排序字段")
    sort_order: str = Field("desc", pattern="^(asc|desc)$", description="排序方向")


class OpeningApprove(BaseModel):
    """
    机会批准模型
    
    目的：用于管理员批准机会
    """
    pass


class OpeningReject(BaseModel):
    """
    机会拒绝模型
    
    目的：用于管理员拒绝机会
    参数说明：
      - reason: 拒绝原因（必填）
    """
    reason: str = Field(..., min_length=1, max_length=500, description="拒绝原因")


class OpeningListResponse(BaseModel):
    """
    机会列表响应模型
    
    目的：用于返回分页的机会列表
    Return: 包含数据列表和分页信息
    """
    items: List[OpeningListItem]
    total: int
    page: int
    page_size: int
    total_pages: int

