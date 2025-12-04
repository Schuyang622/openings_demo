"""
数据库模型 - 机会表
目的：定义机会信息的ORM模型
功能：映射openings表，提供机会数据的对象化访问
"""
from sqlalchemy import Column, BigInteger, String, Enum, DateTime, Text, Boolean, Integer, JSON, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.core.database import Base
import enum


class OpeningType(str, enum.Enum):
    """机会类型枚举"""
    graduate_admission = "graduate_admission"
    internship = "internship"
    full_time = "full_time"
    postdoc = "postdoc"


class OpeningStatus(str, enum.Enum):
    """机会状态枚举"""
    pending = "pending"
    approved = "approved"
    rejected = "rejected"
    expired = "expired"


class Opening(Base):
    """
    机会模型
    
    目的：存储和管理所有招聘/招生机会信息
    功能：
      - 机会信息的完整记录
      - 状态管理和审核流程
      - 浏览和点击统计
      - 支持多种类型的机会
    
    字段说明：
      - id: 机会唯一标识
      - position_title: 职位名称
      - company_name: 公司/机构名称
      - type: 机会类型
      - location: 工作地点
      - remote_allowed: 是否支持远程
      - description: 机会描述
      - requirements: 职位要求
      - submission_email: 投递邮箱
      - apply_url: 申请链接
      - source_platform: 来源平台
      - author_id: 发布者用户ID
      - author_company_page: 发布者公司/个人主页
      - tags: 标签数组（JSON）
      - research_field: 研究领域
      - funding_stage: 融资轮次
      - status: 审核状态
      - reject_reason: 拒绝原因
      - reviewed_by: 审核人ID
      - reviewed_at: 审核时间
      - view_count: 浏览次数
      - click_count: 点击次数
      - created_at: 创建时间
      - updated_at: 更新时间
      - expires_at: 过期时间
    """
    __tablename__ = "openings"
    
    id = Column(BigInteger, primary_key=True, index=True, autoincrement=True)
    
    # 基本信息
    position_title = Column(String(200), nullable=False)
    company_name = Column(String(200), nullable=False)
    type = Column(Enum(OpeningType), nullable=False, index=True)
    
    # 位置信息
    location = Column(String(200), nullable=False, index=True)
    remote_allowed = Column(Boolean, default=False)
    
    # 详细描述
    description = Column(Text, nullable=False)
    requirements = Column(Text, nullable=True)
    
    # 联系和申请信息
    submission_email = Column(String(100), nullable=False)
    apply_url = Column(String(500), nullable=True)
    source_platform = Column(String(50), nullable=True)
    
    # 作者信息
    author_id = Column(BigInteger, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    author_company_page = Column(String(500), nullable=True)
    
    # 标签和分类
    tags = Column(JSON, nullable=True)
    research_field = Column(String(100), nullable=True, index=True)
    funding_stage = Column(String(50), nullable=True)
    
    # 审核状态
    status = Column(Enum(OpeningStatus), default=OpeningStatus.pending, nullable=False, index=True)
    reject_reason = Column(String(500), nullable=True)
    reviewed_by = Column(BigInteger, ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    reviewed_at = Column(DateTime(timezone=True), nullable=True)
    
    # 统计数据
    view_count = Column(Integer, default=0)
    click_count = Column(Integer, default=0)
    
    # 时间戳
    created_at = Column(DateTime(timezone=True), server_default=func.now(), index=True)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    expires_at = Column(DateTime(timezone=True), nullable=True)
    
    # 关联关系
    author = relationship("User", back_populates="openings", foreign_keys=[author_id])
    reviewer = relationship("User", back_populates="reviewed_openings", foreign_keys=[reviewed_by])
    views = relationship("OpeningView", back_populates="opening", cascade="all, delete-orphan")
    clicks = relationship("OpeningClick", back_populates="opening", cascade="all, delete-orphan")

