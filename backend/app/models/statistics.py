"""
数据库模型 - 统计和日志表
目的：定义统计数据和审计日志的ORM模型
功能：
  - 记录用户行为（浏览、点击）
  - 每日统计数据汇总
  - 操作审计日志
"""
from sqlalchemy import Column, BigInteger, String, DateTime, Date, Integer, JSON, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.core.database import Base


class OpeningView(Base):
    """
    机会浏览记录模型
    
    目的：记录用户浏览机会的详细行为
    功能：用于数据分析和个性化推荐
    
    字段说明：
      - id: 记录唯一标识
      - opening_id: 机会ID
      - user_id: 用户ID（未登录则为NULL）
      - ip_address: 访问者IP地址
      - user_agent: 浏览器User-Agent
      - viewed_at: 浏览时间
    """
    __tablename__ = "opening_views"
    
    id = Column(BigInteger, primary_key=True, index=True, autoincrement=True)
    opening_id = Column(BigInteger, ForeignKey("openings.id", ondelete="CASCADE"), nullable=False, index=True)
    user_id = Column(BigInteger, ForeignKey("users.id", ondelete="SET NULL"), nullable=True, index=True)
    ip_address = Column(String(45), nullable=True)
    user_agent = Column(String(500), nullable=True)
    viewed_at = Column(DateTime(timezone=True), server_default=func.now(), index=True)
    
    # 关联关系
    opening = relationship("Opening", back_populates="views")
    user = relationship("User")


class OpeningClick(Base):
    """
    机会点击记录模型
    
    目的：记录用户点击Apply按钮的行为
    功能：用于转化率分析和效果评估
    
    字段说明：
      - id: 记录唯一标识
      - opening_id: 机会ID
      - user_id: 用户ID（未登录则为NULL）
      - ip_address: 访问者IP地址
      - clicked_at: 点击时间
    """
    __tablename__ = "opening_clicks"
    
    id = Column(BigInteger, primary_key=True, index=True, autoincrement=True)
    opening_id = Column(BigInteger, ForeignKey("openings.id", ondelete="CASCADE"), nullable=False, index=True)
    user_id = Column(BigInteger, ForeignKey("users.id", ondelete="SET NULL"), nullable=True, index=True)
    ip_address = Column(String(45), nullable=True)
    clicked_at = Column(DateTime(timezone=True), server_default=func.now(), index=True)
    
    # 关联关系
    opening = relationship("Opening", back_populates="clicks")
    user = relationship("User")


class Statistics(Base):
    """
    每日统计数据模型
    
    目的：存储每日汇总的统计数据
    功能：支持快速的数据监控和报表生成
    
    字段说明：
      - id: 统计记录ID
      - stat_date: 统计日期
      - total_openings: 总机会数
      - new_openings: 新增机会数
      - pending_openings: 待审核机会数
      - approved_openings: 已批准机会数
      - rejected_openings: 已拒绝机会数
      - total_views: 总浏览量
      - total_clicks: 总点击量
      - created_at: 创建时间
    """
    __tablename__ = "statistics"
    
    id = Column(BigInteger, primary_key=True, index=True, autoincrement=True)
    stat_date = Column(Date, unique=True, nullable=False, index=True)
    total_openings = Column(Integer, default=0)
    new_openings = Column(Integer, default=0)
    pending_openings = Column(Integer, default=0)
    approved_openings = Column(Integer, default=0)
    rejected_openings = Column(Integer, default=0)
    total_views = Column(Integer, default=0)
    total_clicks = Column(Integer, default=0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class AuditLog(Base):
    """
    操作审计日志模型
    
    目的：记录所有重要的系统操作
    功能：用于审计追踪和问题排查
    
    字段说明：
      - id: 日志ID
      - user_id: 操作用户ID
      - action: 操作类型（create/update/delete/approve/reject）
      - resource_type: 资源类型（opening/user）
      - resource_id: 资源ID
      - details: 操作详情（JSON格式）
      - ip_address: 操作者IP
      - created_at: 操作时间
    """
    __tablename__ = "audit_logs"
    
    id = Column(BigInteger, primary_key=True, index=True, autoincrement=True)
    user_id = Column(BigInteger, ForeignKey("users.id", ondelete="SET NULL"), nullable=True, index=True)
    action = Column(String(50), nullable=False)
    resource_type = Column(String(50), nullable=False, index=True)
    resource_id = Column(BigInteger, nullable=True, index=True)
    details = Column(JSON, nullable=True)
    ip_address = Column(String(45), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), index=True)
    
    # 关联关系
    user = relationship("User")

