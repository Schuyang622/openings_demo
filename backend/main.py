"""
Openings Platform 后端应用主入口
目的：启动FastAPI应用服务器
功能：
  - 配置FastAPI应用
  - 注册路由
  - 配置中间件
  - 配置CORS
  - 启动服务器
"""
import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from app.core import settings
from app.api import api_router
from loguru import logger
import sys

# 配置日志
logger.remove()
logger.add(
    sys.stdout,
    format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - <level>{message}</level>",
    level=settings.LOG_LEVEL
)

# 创建FastAPI应用实例
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="""
    Openings Platform API - 机会发布和管理平台
    
    ## 功能模块
    
    * **用户认证** - 注册、登录、用户信息管理
    * **机会管理** - 机会列表、详情、提交
    * **管理员功能** - 机会审核、内容管理
    * **数据统计** - 浏览和点击统计、数据监控
    
    ## 认证方式
    
    使用JWT Bearer Token认证。在请求头中添加：
    ```
    Authorization: Bearer <your_token>
    ```
    """,
    docs_url="/docs" if settings.is_dev else None,  # 生产环境关闭文档
    redoc_url="/redoc" if settings.is_dev else None
)

# 配置CORS中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# 全局异常处理
@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    """
    全局异常处理器
    
    核心功能：捕获所有未处理的异常并返回标准格式
    执行步骤：
      1. 记录异常日志
      2. 返回统一的错误响应
    
    参数说明：
      request: 请求对象
      exc: 异常对象
    
    Return: JSON错误响应
    """
    logger.error(f"未处理的异常: {exc}")
    return JSONResponse(
        status_code=500,
        content={
            "code": 500,
            "message": "服务器内部错误",
            "detail": str(exc) if settings.is_dev else None
        }
    )


# 健康检查端点
@app.get("/health", tags=["健康检查"])
async def health_check():
    """
    健康检查
    
    核心功能：用于监控系统检查服务是否正常运行
    
    Return: 服务状态信息
    """
    return {
        "status": "healthy",
        "app_name": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "environment": settings.APP_ENV
    }


# 根路径
@app.get("/", tags=["根路径"])
async def root():
    """
    根路径欢迎信息
    
    Return: 欢迎信息和API文档链接
    """
    return {
        "message": "欢迎使用 Openings Platform API",
        "version": settings.APP_VERSION,
        "docs": "/docs" if settings.is_dev else "文档已在生产环境中禁用",
        "health": "/health"
    }


# 注册API路由
app.include_router(api_router, prefix="/api")


# 启动事件
@app.on_event("startup")
async def startup_event():
    """
    应用启动事件
    
    核心功能：在应用启动时执行初始化操作
    执行步骤：
      1. 记录启动日志
      2. 显示配置信息
      3. 创建必要的目录
    """
    logger.info(f"🚀 {settings.APP_NAME} v{settings.APP_VERSION} 启动中...")
    logger.info(f"📌 环境: {settings.APP_ENV}")
    logger.info(f"🌐 监听: {settings.APP_HOST}:{settings.APP_PORT}")
    logger.info(f"📚 API文档: http://{settings.APP_HOST}:{settings.APP_PORT}/docs")
    
    # 创建必要的目录
    import os
    os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
    os.makedirs(settings.LOG_DIR, exist_ok=True)
    logger.info("✅ 目录初始化完成")


# 关闭事件
@app.on_event("shutdown")
async def shutdown_event():
    """
    应用关闭事件
    
    核心功能：在应用关闭时执行清理操作
    """
    logger.info(f"👋 {settings.APP_NAME} 正在关闭...")


# 主函数
def main():
    """
    主函数
    
    核心功能：启动uvicorn服务器
    执行步骤：
      1. 读取配置
      2. 启动服务器
      3. 根据环境选择是否开启热重载
    """
    uvicorn.run(
        "main:app",
        host=settings.APP_HOST,
        port=settings.APP_PORT,
        reload=settings.is_dev,  # 开发环境启用热重载
        log_level=settings.LOG_LEVEL.lower()
    )


if __name__ == "__main__":
    main()

