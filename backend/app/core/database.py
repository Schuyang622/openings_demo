"""
数据库连接模块
目的：管理SQLAlchemy数据库引擎和会话
功能：
  - 创建数据库引擎
  - 提供数据库会话工厂
  - 定义基础模型类
"""
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from .config import settings

# 创建数据库引擎
# 参数说明：
#   - pool_pre_ping: 每次从池中获取连接时先测试连接是否有效
#   - pool_recycle: 连接回收时间（秒），防止MySQL连接超时
#   - echo: 是否打印SQL语句，开发环境开启
engine = create_engine(
    settings.database_url,
    pool_pre_ping=True,
    pool_recycle=3600,
    echo=settings.is_dev
)

# 创建会话工厂
# autocommit=False: 需要显式提交事务
# autoflush=False: 需要显式刷新
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 创建模型基类
Base = declarative_base()


def get_db():
    """
    数据库会话依赖项
    
    核心功能：为每个请求提供独立的数据库会话
    执行步骤：
      1. 创建数据库会话
      2. yield会话给调用者
      3. 请求结束后自动关闭会话
    
    Return: SQLAlchemy数据库会话
    
    使用示例：
      @app.get("/items")
      def get_items(db: Session = Depends(get_db)):
          return db.query(Item).all()
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

