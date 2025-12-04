"""
Pydantic Schemas - 统计相关
目的：定义统计数据的API数据模型
功能：数据验证、序列化和文档生成
"""
from typing import Optional
from datetime import datetime, date
from pydantic import BaseModel, Field


class DashboardStats(BaseModel):
    """
    仪表盘统计模型
    
    目的：用于首页展示的实时统计数据
    Return: 包含总列表数、今日更新数和最后刷新时间
    """
    total_listings: int = Field(..., description="总列表数")
    updated_today: int = Field(..., description="今日更新数")
    last_refresh: datetime = Field(..., description="最后刷新时间")
    pending_count: int = Field(0, description="待审核数量")
    approved_count: int = Field(0, description="已批准数量")
    rejected_count: int = Field(0, description="已拒绝数量")


class OpeningStats(BaseModel):
    """
    单个机会统计模型
    
    目的：用于监控单个机会的浏览和点击数据
    Return: 包含浏览次数、点击次数和转化率
    """
    opening_id: int
    view_count: int
    click_count: int
    conversion_rate: float = Field(..., description="转化率（点击/浏览）")


class DailyStatistics(BaseModel):
    """
    每日统计模型
    
    目的：用于展示每日汇总数据
    Return: 包含各状态机会数量和用户行为数据
    """
    stat_date: date
    total_openings: int
    new_openings: int
    pending_openings: int
    approved_openings: int
    rejected_openings: int
    total_views: int
    total_clicks: int
    
    class Config:
        from_attributes = True


class ViewRecord(BaseModel):
    """
    浏览记录模型
    
    目的：用于记录机会浏览行为
    参数说明：
      - ip_address: 访问者IP（可选）
      - user_agent: 浏览器信息（可选）
    """
    ip_address: Optional[str] = None
    user_agent: Optional[str] = None


class ClickRecord(BaseModel):
    """
    点击记录模型
    
    目的：用于记录Apply按钮点击行为
    参数说明：
      - ip_address: 访问者IP（可选）
    """
    ip_address: Optional[str] = None


class AuditLogResponse(BaseModel):
    """
    审计日志响应模型
    
    目的：用于返回操作日志
    Return: 包含操作的完整信息
    """
    id: int
    user_id: Optional[int]
    action: str
    resource_type: str
    resource_id: Optional[int]
    details: Optional[dict]
    ip_address: Optional[str]
    created_at: datetime
    
    class Config:
        from_attributes = True

