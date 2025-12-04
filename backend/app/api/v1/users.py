"""
API路由 - 用户认证
目的：处理用户注册、登录和信息管理
功能：
  - 用户注册
  - 用户登录
  - 获取用户信息
  - 更新用户信息
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core import get_db, verify_password, create_access_token
from app.schemas import (
    UserCreate,
    UserLogin,
    UserResponse,
    UserUpdate,
    Token,
    ResponseModel
)
from app.crud import user as user_crud
from app.api.deps import get_current_active_user
from app.models import User

router = APIRouter()


@router.post("/register", response_model=ResponseModel[UserResponse], summary="用户注册")
def register(
    user_in: UserCreate,
    db: Session = Depends(get_db)
):
    """
    用户注册
    
    核心功能：创建新用户账户
    执行步骤：
      1. 检查用户名是否已存在
      2. 检查邮箱是否已存在
      3. 创建用户
      4. 返回用户信息
    
    参数说明：
      user_in: 用户注册数据
      db: 数据库会话
    
    Return: 包含用户信息的响应模型
    """
    # 检查用户名是否已存在
    existing_user = user_crud.get_user_by_username(db, user_in.username)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="用户名已存在"
        )
    
    # 检查邮箱是否已存在
    existing_email = user_crud.get_user_by_email(db, user_in.email)
    if existing_email:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="邮箱已被注册"
        )
    
    # 创建用户
    user = user_crud.create_user(db, user_in)
    
    return ResponseModel(
        code=200,
        message="注册成功",
        data=user
    )


@router.post("/login", response_model=ResponseModel[Token], summary="用户登录")
def login(
    login_data: UserLogin,
    db: Session = Depends(get_db)
):
    """
    用户登录
    
    核心功能：验证用户凭据并返回JWT令牌
    执行步骤：
      1. 根据用户名或邮箱查找用户
      2. 验证密码
      3. 生成JWT访问令牌
      4. 返回令牌
    
    参数说明：
      login_data: 登录数据（用户名/邮箱和密码）
      db: 数据库会话
    
    Return: 包含访问令牌的响应模型
    """
    # 查找用户
    user = user_crud.get_user_by_username_or_email(db, login_data.username)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="用户名或密码错误"
        )
    
    # 验证密码
    if not verify_password(login_data.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="用户名或密码错误"
        )
    
    # 检查账户状态
    if user.status != "active":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="账户已被禁用或封禁"
        )
    
    # 生成访问令牌
    access_token = create_access_token(
        data={"user_id": user.id, "username": user.username}
    )
    
    return ResponseModel(
        code=200,
        message="登录成功",
        data=Token(access_token=access_token)
    )


@router.get("/me", response_model=ResponseModel[UserResponse], summary="获取当前用户信息")
def get_current_user_info(
    current_user: User = Depends(get_current_active_user)
):
    """
    获取当前登录用户信息
    
    核心功能：返回当前用户的详细信息
    
    参数说明：
      current_user: 当前登录用户
    
    Return: 包含用户信息的响应模型
    """
    return ResponseModel(
        code=200,
        message="获取成功",
        data=current_user
    )


@router.put("/me", response_model=ResponseModel[UserResponse], summary="更新当前用户信息")
def update_current_user_info(
    user_update: UserUpdate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """
    更新当前用户信息
    
    核心功能：允许用户更新自己的个人信息
    执行步骤：
      1. 检查用户名是否被占用（如果要修改）
      2. 检查邮箱是否被占用（如果要修改）
      3. 更新用户信息
      4. 返回更新后的信息
    
    参数说明：
      user_update: 要更新的用户数据
      current_user: 当前登录用户
      db: 数据库会话
    
    Return: 包含更新后用户信息的响应模型
    """
    # 检查用户名是否被占用
    if user_update.username:
        existing = user_crud.get_user_by_username(db, user_update.username)
        if existing and existing.id != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="用户名已被占用"
            )
    
    # 检查邮箱是否被占用
    if user_update.email:
        existing = user_crud.get_user_by_email(db, user_update.email)
        if existing and existing.id != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="邮箱已被占用"
            )
    
    # 更新用户
    updated_user = user_crud.update_user(db, current_user.id, user_update)
    
    return ResponseModel(
        code=200,
        message="更新成功",
        data=updated_user
    )

