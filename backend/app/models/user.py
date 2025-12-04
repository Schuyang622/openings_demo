"""
数据库模型 - 用户表
目的：定义用户数据的ORM模型
功能：映射users表，提供用户数据的对象化访问
"""
from sqlalchemy import Column, BigInteger, String, Enum, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.core.database import Base
import enum


class UserRole(str, enum.Enum):
    """用户角色枚举"""
    user = "user"
    recruiter = "recruiter"
    admin = "admin"


class UserStatus(str, enum.Enum):
    """用户状态枚举"""
    active = "active"
    inactive = "inactive"
    banned = "banned"


class User(Base):
    """
    用户模型
    
    目的：存储和管理用户账户信息
    功能：
      - 用户认证和授权
      - 用户资料管理
      - 与机会发布的关联
    
    字段说明：
      - id: 用户唯一标识
      - username: 用户名，用于显示和登录
      - email: 用户邮箱
      - password_hash: 密码哈希值
      - avatar_url: 用户头像URL
      - role: 用户角色（user/recruiter/admin）
      - status: 账户状态（active/inactive/banned）
      - created_at: 创建时间
      - updated_at: 更新时间
    """
    __tablename__ = "users"
    
    id = Column(BigInteger, primary_key=True, index=True, autoincrement=True)
    username = Column(String(50), unique=True, nullable=False, index=True)
    email = Column(String(100), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    avatar_url = Column(String(500), nullable=True)
    role = Column(Enum(UserRole), default=UserRole.user, nullable=False, index=True)
    status = Column(Enum(UserStatus), default=UserStatus.active, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    # 关联关系
    openings = relationship("Opening", back_populates="author", foreign_keys="Opening.author_id")
    reviewed_openings = relationship("Opening", back_populates="reviewer", foreign_keys="Opening.reviewed_by")

