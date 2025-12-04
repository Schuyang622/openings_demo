"""
CRUD操作 - 用户管理
目的：提供用户相关的数据库操作函数
功能：
  - 用户的增删改查
  - 用户认证
  - 用户信息更新
"""
from typing import Optional
from sqlalchemy.orm import Session
from sqlalchemy import or_
from app.models import User, UserRole, UserStatus
from app.schemas import UserCreate, UserUpdate
from app.core.security import get_password_hash


def get_user_by_id(db: Session, user_id: int) -> Optional[User]:
    """
    根据ID获取用户
    
    核心功能：通过用户ID查询用户信息
    执行步骤：
      1. 查询数据库
      2. 返回用户对象或None
    
    参数说明：
      db: 数据库会话
      user_id: 用户ID
    
    Return: User对象或None
    """
    return db.query(User).filter(User.id == user_id).first()


def get_user_by_username(db: Session, username: str) -> Optional[User]:
    """
    根据用户名获取用户
    
    核心功能：通过用户名查询用户信息
    
    参数说明：
      db: 数据库会话
      username: 用户名
    
    Return: User对象或None
    """
    return db.query(User).filter(User.username == username).first()


def get_user_by_email(db: Session, email: str) -> Optional[User]:
    """
    根据邮箱获取用户
    
    核心功能：通过邮箱地址查询用户信息
    
    参数说明：
      db: 数据库会话
      email: 邮箱地址
    
    Return: User对象或None
    """
    return db.query(User).filter(User.email == email).first()


def get_user_by_username_or_email(db: Session, identifier: str) -> Optional[User]:
    """
    根据用户名或邮箱获取用户
    
    核心功能：支持用户使用用户名或邮箱登录
    执行步骤：
      1. 同时查询username和email字段
      2. 返回匹配的用户
    
    参数说明：
      db: 数据库会话
      identifier: 用户名或邮箱
    
    Return: User对象或None
    """
    return db.query(User).filter(
        or_(User.username == identifier, User.email == identifier)
    ).first()


def create_user(db: Session, user: UserCreate, role: UserRole = UserRole.user) -> User:
    """
    创建新用户
    
    核心功能：注册新用户到数据库
    执行步骤：
      1. 将密码加密为哈希值
      2. 创建User对象
      3. 保存到数据库
      4. 返回创建的用户
    
    参数说明：
      db: 数据库会话
      user: 用户创建数据
      role: 用户角色（默认为普通用户）
    
    Return: 创建的User对象
    """
    hashed_password = get_password_hash(user.password)
    db_user = User(
        username=user.username,
        email=user.email,
        password_hash=hashed_password,
        role=role,
        status=UserStatus.active
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def update_user(db: Session, user_id: int, user_update: UserUpdate) -> Optional[User]:
    """
    更新用户信息
    
    核心功能：更新用户的个人信息
    执行步骤：
      1. 查询用户
      2. 更新提供的字段
      3. 如果包含密码，则加密后更新
      4. 保存并返回
    
    参数说明：
      db: 数据库会话
      user_id: 用户ID
      user_update: 要更新的字段
    
    Return: 更新后的User对象或None
    """
    db_user = get_user_by_id(db, user_id)
    if not db_user:
        return None
    
    update_data = user_update.model_dump(exclude_unset=True)
    
    # 如果包含密码，需要加密
    if "password" in update_data:
        update_data["password_hash"] = get_password_hash(update_data.pop("password"))
    
    for field, value in update_data.items():
        setattr(db_user, field, value)
    
    db.commit()
    db.refresh(db_user)
    return db_user


def delete_user(db: Session, user_id: int) -> bool:
    """
    删除用户
    
    核心功能：从数据库中删除用户
    执行步骤：
      1. 查询用户
      2. 删除用户记录
      3. 提交事务
    
    参数说明：
      db: 数据库会话
      user_id: 用户ID
    
    Return: 成功返回True，失败返回False
    """
    db_user = get_user_by_id(db, user_id)
    if not db_user:
        return False
    
    db.delete(db_user)
    db.commit()
    return True


def update_user_status(db: Session, user_id: int, status: UserStatus) -> Optional[User]:
    """
    更新用户状态
    
    核心功能：更改用户账户状态（激活/禁用/封禁）
    
    参数说明：
      db: 数据库会话
      user_id: 用户ID
      status: 新的状态
    
    Return: 更新后的User对象或None
    """
    db_user = get_user_by_id(db, user_id)
    if not db_user:
        return None
    
    db_user.status = status
    db.commit()
    db.refresh(db_user)
    return db_user

