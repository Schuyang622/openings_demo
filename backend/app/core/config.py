"""
核心配置模块
目的：管理应用的所有配置项，包括数据库、认证、CORS等
功能：
  - 从环境变量加载配置
  - 提供类型安全的配置访问
  - 支持不同环境配置（dev/test/prod）
"""
from typing import List
from pydantic_settings import BaseSettings
from pydantic import AnyHttpUrl


class Settings(BaseSettings):
    """
    应用配置类
    使用 Pydantic Settings 自动从环境变量加载配置
    
    参数说明：
      - APP_ENV: 应用环境（dev/test/prod）
      - APP_NAME: 应用名称
      - DATABASE_*: 数据库连接配置
      - SECRET_KEY: JWT密钥
      - CORS_ORIGINS: 允许的跨域来源
    """
    # 应用配置
    APP_ENV: str = "dev"
    APP_NAME: str = "Openings Platform"
    APP_VERSION: str = "1.0.0"
    APP_HOST: str = "0.0.0.0"
    APP_PORT: int = 8000
    
    # 数据库配置
    DATABASE_HOST: str = "localhost"
    DATABASE_PORT: int = 3306
    DATABASE_USER: str = "root"
    DATABASE_PASSWORD: str = "123456"
    DATABASE_NAME: str = "openings_db"
    
    # JWT认证配置
    SECRET_KEY: str = "your-secret-key-change-this-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440  # 24小时
    
    # CORS配置
    CORS_ORIGINS: List[str] = [
        "http://localhost:3000", 
        "http://localhost:5173",      # PC前端
        "http://localhost:8080",      # 移动端
        "http://127.0.0.1:8080"       # 移动端备用
    ]
    
    # 文件上传配置
    UPLOAD_DIR: str = "./uploads"
    MAX_UPLOAD_SIZE: int = 5242880  # 5MB
    
    # 日志配置
    LOG_LEVEL: str = "INFO"
    LOG_DIR: str = "./logs"
    
    @property
    def database_url(self) -> str:
        """
        构建数据库连接URL
        Return: MySQL连接字符串
        """
        return f"mysql+pymysql://{self.DATABASE_USER}:{self.DATABASE_PASSWORD}@{self.DATABASE_HOST}:{self.DATABASE_PORT}/{self.DATABASE_NAME}?charset=utf8mb4"
    
    @property
    def is_dev(self) -> bool:
        """判断是否为开发环境"""
        return self.APP_ENV == "dev"
    
    @property
    def is_prod(self) -> bool:
        """判断是否为生产环境"""
        return self.APP_ENV == "prod"
    
    class Config:
        env_file = ".env"
        case_sensitive = True


# 创建全局配置实例
settings = Settings()

