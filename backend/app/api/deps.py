"""
API依赖项模块
目的：提供API路由的通用依赖项
功能：
  - 获取当前登录用户
  - 验证管理员权限
  - 获取客户端IP
"""
from typing import Optional
from fastapi import Depends, HTTPException, status, Request
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from app.core import get_db, decode_access_token
from app.models import User, UserRole
from app.crud import user as user_crud

# HTTP Bearer认证方案
security = HTTPBearer(auto_error=False)


def get_current_user(
    credentials: Optional[HTTPAuthorizationCredentials] = Depends(security),
    db: Session = Depends(get_db)
) -> Optional[User]:
    """
    获取当前登录用户（可选）
    
    核心功能：从JWT令牌中解析用户信息
    执行步骤：
      1. 从请求头获取Bearer令牌
      2. 解码令牌获取用户ID
      3. 查询数据库获取用户信息
      4. 返回用户对象或None
    
    参数说明：
      credentials: HTTP认证凭据
      db: 数据库会话
    
    Return: User对象或None
    """
    if not credentials:
        return None
    
    token = credentials.credentials
    payload = decode_access_token(token)
    
    if not payload:
        return None
    
    user_id = payload.get("user_id")
    if not user_id:
        return None
    
    user = user_crud.get_user_by_id(db, user_id)
    return user


def get_current_active_user(
    current_user: Optional[User] = Depends(get_current_user)
) -> User:
    """
    获取当前登录用户（必需）
    
    核心功能：确保用户已登录并处于活跃状态
    执行步骤：
      1. 检查用户是否存在
      2. 检查用户是否处于活跃状态
      3. 返回用户对象或抛出异常
    
    参数说明：
      current_user: 当前用户（可能为None）
    
    Return: User对象
    Raises: HTTPException 401 未授权
    """
    if not current_user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="未登录或令牌无效",
            headers={"WWW-Authenticate": "Bearer"}
        )
    
    if current_user.status != "active":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="账户已被禁用或封禁"
        )
    
    return current_user


def get_current_admin_user(
    current_user: User = Depends(get_current_active_user)
) -> User:
    """
    获取当前管理员用户
    
    核心功能：确保用户具有管理员权限
    执行步骤：
      1. 获取当前活跃用户
      2. 检查用户角色是否为admin
      3. 返回用户对象或抛出异常
    
    参数说明：
      current_user: 当前活跃用户
    
    Return: 管理员User对象
    Raises: HTTPException 403 禁止访问
    """
    if current_user.role != UserRole.admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="需要管理员权限"
        )
    
    return current_user


def get_client_ip(request: Request) -> str:
    """
    获取客户端IP地址
    
    核心功能：从请求中提取真实IP地址
    执行步骤：
      1. 尝试从X-Forwarded-For头获取
      2. 尝试从X-Real-IP头获取
      3. 使用client.host作为备选
    
    参数说明：
      request: FastAPI请求对象
    
    Return: IP地址字符串
    """
    # 优先从X-Forwarded-For获取（代理或负载均衡环境）
    forwarded = request.headers.get("X-Forwarded-For")
    if forwarded:
        return forwarded.split(",")[0].strip()
    
    # 从X-Real-IP获取
    real_ip = request.headers.get("X-Real-IP")
    if real_ip:
        return real_ip
    
    # 直接从客户端获取
    if request.client:
        return request.client.host
    
    return "unknown"

