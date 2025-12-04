"""
Pydantic Schemas - 用户相关
目的：定义API请求和响应的数据模型
功能：数据验证、序列化和文档生成
"""
from typing import Optional
from datetime import datetime
from pydantic import BaseModel, EmailStr, Field
from app.models.user import UserRole, UserStatus


class UserBase(BaseModel):
    """用户基础模型"""
    username: str = Field(..., min_length=3, max_length=50, description="用户名")
    email: EmailStr = Field(..., description="邮箱地址")


class UserCreate(UserBase):
    """
    用户创建模型
    
    目的：用于用户注册请求
    参数说明：
      - username: 用户名（3-50字符）
      - email: 邮箱地址
      - password: 密码（6-50字符）
    """
    password: str = Field(..., min_length=6, max_length=50, description="密码")


class UserLogin(BaseModel):
    """
    用户登录模型
    
    目的：用于用户登录请求
    参数说明：
      - username: 用户名或邮箱
      - password: 密码
    """
    username: str = Field(..., description="用户名或邮箱")
    password: str = Field(..., description="密码")


class UserUpdate(BaseModel):
    """
    用户更新模型
    
    目的：用于更新用户信息
    参数说明：所有字段均为可选
    """
    username: Optional[str] = Field(None, min_length=3, max_length=50)
    email: Optional[EmailStr] = None
    avatar_url: Optional[str] = Field(None, max_length=500)
    password: Optional[str] = Field(None, min_length=6, max_length=50)


class UserResponse(UserBase):
    """
    用户响应模型
    
    目的：用于API返回用户信息
    Return: 包含用户公开信息（不含密码）
    """
    id: int
    avatar_url: Optional[str]
    role: UserRole
    status: UserStatus
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class UserBrief(BaseModel):
    """
    用户简要信息模型
    
    目的：用于在其他模型中嵌套显示用户信息
    """
    id: int
    username: str
    avatar_url: Optional[str]
    
    class Config:
        from_attributes = True


class Token(BaseModel):
    """
    JWT令牌响应模型
    
    目的：用于登录成功后返回访问令牌
    参数说明：
      - access_token: JWT访问令牌
      - token_type: 令牌类型（固定为"bearer"）
    """
    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    """
    令牌数据模型
    
    目的：用于解析JWT令牌中的数据
    参数说明：
      - user_id: 用户ID
      - username: 用户名
    """
    user_id: Optional[int] = None
    username: Optional[str] = None

