"""
安全和认证模块
目的：处理密码加密、JWT令牌生成和验证
功能：
  - 密码哈希和验证
  - JWT访问令牌的创建和解析
  - 用户认证和授权
"""
from datetime import datetime, timedelta
from typing import Optional
from jose import JWTError, jwt
from passlib.context import CryptContext
from .config import settings


# 密码加密上下文
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    验证密码
    
    核心功能：使用bcrypt算法验证明文密码与哈希值是否匹配
    执行步骤：
      1. 接收明文密码和哈希密码
      2. 使用bcrypt比对
      3. 返回验证结果
    
    参数说明：
      plain_password: 用户输入的明文密码
      hashed_password: 数据库中存储的密码哈希值
    
    Return: 布尔值，True表示密码正确
    """
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password: str) -> str:
    """
    生成密码哈希
    
    核心功能：将明文密码加密为bcrypt哈希值
    执行步骤：
      1. 接收明文密码
      2. 使用bcrypt算法生成哈希
      3. 返回哈希值用于存储
    
    参数说明：
      password: 待加密的明文密码
    
    Return: bcrypt哈希字符串
    """
    return pwd_context.hash(password)


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    """
    创建JWT访问令牌
    
    核心功能：生成包含用户信息的JWT令牌
    执行步骤：
      1. 复制传入的数据字典
      2. 计算令牌过期时间
      3. 添加过期时间到payload
      4. 使用密钥签名并返回令牌
    
    参数说明：
      data: 要编码到令牌中的数据（通常包含user_id和username）
      expires_delta: 可选的过期时间间隔，默认使用配置值
    
    Return: JWT令牌字符串
    """
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    return encoded_jwt


def decode_access_token(token: str) -> Optional[dict]:
    """
    解码JWT访问令牌
    
    核心功能：验证并解析JWT令牌
    执行步骤：
      1. 接收JWT令牌字符串
      2. 使用密钥和算法验证签名
      3. 解析payload数据
      4. 返回解码后的数据或None（失败时）
    
    参数说明：
      token: JWT令牌字符串
    
    Return: 解码后的payload字典，验证失败返回None
    """
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        return payload
    except JWTError:
        return None

