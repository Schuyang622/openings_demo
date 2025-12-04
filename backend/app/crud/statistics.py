"""
CRUD操作 - 统计管理
目的：提供统计数据相关的数据库操作函数
功能：
  - 记录浏览和点击行为
  - 查询统计数据
  - 生成数据报表
  - 记录审计日志
"""
from typing import Optional, List
from datetime import datetime, date, timedelta
from sqlalchemy.orm import Session
from sqlalchemy import func, and_
from app.models import (
    Opening,
    OpeningView,
    OpeningClick,
    Statistics,
    AuditLog,
    OpeningStatus
)


def record_view(
    db: Session,
    opening_id: int,
    user_id: Optional[int] = None,
    ip_address: Optional[str] = None,
    user_agent: Optional[str] = None
) -> OpeningView:
    """
    记录机会浏览
    
    核心功能：记录用户浏览机会的行为
    执行步骤：
      1. 创建浏览记录
      2. 保存到数据库
      3. 增加机会的浏览计数
    
    参数说明：
      db: 数据库会话
      opening_id: 机会ID
      user_id: 用户ID（可选）
      ip_address: 访问者IP（可选）
      user_agent: 浏览器信息（可选）
    
    Return: OpeningView对象
    """
    view_record = OpeningView(
        opening_id=opening_id,
        user_id=user_id,
        ip_address=ip_address,
        user_agent=user_agent
    )
    db.add(view_record)
    
    # 增加浏览计数
    db.query(Opening).filter(Opening.id == opening_id).update(
        {Opening.view_count: Opening.view_count + 1}
    )
    
    db.commit()
    db.refresh(view_record)
    return view_record


def record_click(
    db: Session,
    opening_id: int,
    user_id: Optional[int] = None,
    ip_address: Optional[str] = None
) -> OpeningClick:
    """
    记录机会点击
    
    核心功能：记录用户点击Apply按钮的行为
    执行步骤：
      1. 创建点击记录
      2. 保存到数据库
      3. 增加机会的点击计数
    
    参数说明：
      db: 数据库会话
      opening_id: 机会ID
      user_id: 用户ID（可选）
      ip_address: 访问者IP（可选）
    
    Return: OpeningClick对象
    """
    click_record = OpeningClick(
        opening_id=opening_id,
        user_id=user_id,
        ip_address=ip_address
    )
    db.add(click_record)
    
    # 增加点击计数
    db.query(Opening).filter(Opening.id == opening_id).update(
        {Opening.click_count: Opening.click_count + 1}
    )
    
    db.commit()
    db.refresh(click_record)
    return click_record


def get_dashboard_stats(db: Session) -> dict:
    """
    获取仪表盘统计数据
    
    核心功能：提供首页实时统计信息
    执行步骤：
      1. 统计总机会数（已批准）
      2. 统计今日更新数
      3. 统计各状态机会数
      4. 返回汇总数据
    
    参数说明：
      db: 数据库会话
    
    Return: 包含统计信息的字典
    """
    # 总列表数（已批准）
    total_listings = db.query(Opening).filter(
        Opening.status == OpeningStatus.approved
    ).count()
    
    # 今日更新数
    today = date.today()
    updated_today = db.query(Opening).filter(
        and_(
            Opening.status == OpeningStatus.approved,
            func.date(Opening.created_at) == today
        )
    ).count()
    
    # 各状态统计
    pending_count = db.query(Opening).filter(
        Opening.status == OpeningStatus.pending
    ).count()
    
    approved_count = db.query(Opening).filter(
        Opening.status == OpeningStatus.approved
    ).count()
    
    rejected_count = db.query(Opening).filter(
        Opening.status == OpeningStatus.rejected
    ).count()
    
    return {
        "total_listings": total_listings,
        "updated_today": updated_today,
        "last_refresh": datetime.utcnow(),
        "pending_count": pending_count,
        "approved_count": approved_count,
        "rejected_count": rejected_count
    }


def get_opening_stats(db: Session, opening_id: int) -> Optional[dict]:
    """
    获取单个机会的统计数据
    
    核心功能：查询机会的浏览和点击数据
    
    参数说明：
      db: 数据库会话
      opening_id: 机会ID
    
    Return: 包含统计信息的字典或None
    """
    opening = db.query(Opening).filter(Opening.id == opening_id).first()
    if not opening:
        return None
    
    conversion_rate = 0.0
    if opening.view_count > 0:
        conversion_rate = (opening.click_count / opening.view_count) * 100
    
    return {
        "opening_id": opening_id,
        "view_count": opening.view_count,
        "click_count": opening.click_count,
        "conversion_rate": round(conversion_rate, 2)
    }


def get_daily_statistics(db: Session, start_date: date, end_date: date) -> List[Statistics]:
    """
    获取日期范围内的统计数据
    
    核心功能：查询指定时间段的每日统计
    
    参数说明：
      db: 数据库会话
      start_date: 开始日期
      end_date: 结束日期
    
    Return: Statistics对象列表
    """
    return db.query(Statistics).filter(
        and_(
            Statistics.stat_date >= start_date,
            Statistics.stat_date <= end_date
        )
    ).order_by(Statistics.stat_date).all()


def create_audit_log(
    db: Session,
    user_id: Optional[int],
    action: str,
    resource_type: str,
    resource_id: Optional[int] = None,
    details: Optional[dict] = None,
    ip_address: Optional[str] = None
) -> AuditLog:
    """
    创建审计日志
    
    核心功能：记录系统操作日志
    执行步骤：
      1. 创建日志记录
      2. 保存到数据库
      3. 返回日志对象
    
    参数说明：
      db: 数据库会话
      user_id: 操作用户ID
      action: 操作类型（create/update/delete/approve/reject）
      resource_type: 资源类型（opening/user）
      resource_id: 资源ID
      details: 操作详情（字典）
      ip_address: 操作者IP
    
    Return: AuditLog对象
    """
    audit_log = AuditLog(
        user_id=user_id,
        action=action,
        resource_type=resource_type,
        resource_id=resource_id,
        details=details,
        ip_address=ip_address
    )
    db.add(audit_log)
    db.commit()
    db.refresh(audit_log)
    return audit_log


def get_audit_logs(
    db: Session,
    user_id: Optional[int] = None,
    resource_type: Optional[str] = None,
    limit: int = 100
) -> List[AuditLog]:
    """
    获取审计日志列表
    
    核心功能：查询操作日志
    执行步骤：
      1. 构建查询
      2. 应用筛选条件
      3. 按时间倒序排列
      4. 限制返回数量
    
    参数说明：
      db: 数据库会话
      user_id: 用户ID筛选（可选）
      resource_type: 资源类型筛选（可选）
      limit: 返回数量限制
    
    Return: AuditLog对象列表
    """
    query = db.query(AuditLog)
    
    if user_id:
        query = query.filter(AuditLog.user_id == user_id)
    
    if resource_type:
        query = query.filter(AuditLog.resource_type == resource_type)
    
    return query.order_by(AuditLog.created_at.desc()).limit(limit).all()


def update_daily_statistics(db: Session, target_date: date) -> Statistics:
    """
    更新每日统计数据
    
    核心功能：计算并更新指定日期的统计信息
    执行步骤：
      1. 统计各类机会数量
      2. 统计当日浏览和点击量
      3. 更新或创建统计记录
    
    参数说明：
      db: 数据库会话
      target_date: 目标日期
    
    Return: Statistics对象
    """
    # 统计总机会数
    total = db.query(Opening).filter(
        func.date(Opening.created_at) <= target_date
    ).count()
    
    # 统计新增机会数
    new = db.query(Opening).filter(
        func.date(Opening.created_at) == target_date
    ).count()
    
    # 统计各状态数量
    pending = db.query(Opening).filter(
        and_(
            Opening.status == OpeningStatus.pending,
            func.date(Opening.created_at) <= target_date
        )
    ).count()
    
    approved = db.query(Opening).filter(
        and_(
            Opening.status == OpeningStatus.approved,
            func.date(Opening.created_at) <= target_date
        )
    ).count()
    
    rejected = db.query(Opening).filter(
        and_(
            Opening.status == OpeningStatus.rejected,
            func.date(Opening.created_at) <= target_date
        )
    ).count()
    
    # 统计当日浏览量
    views = db.query(OpeningView).filter(
        func.date(OpeningView.viewed_at) == target_date
    ).count()
    
    # 统计当日点击量
    clicks = db.query(OpeningClick).filter(
        func.date(OpeningClick.clicked_at) == target_date
    ).count()
    
    # 更新或创建统计记录
    stat = db.query(Statistics).filter(Statistics.stat_date == target_date).first()
    if stat:
        stat.total_openings = total
        stat.new_openings = new
        stat.pending_openings = pending
        stat.approved_openings = approved
        stat.rejected_openings = rejected
        stat.total_views = views
        stat.total_clicks = clicks
    else:
        stat = Statistics(
            stat_date=target_date,
            total_openings=total,
            new_openings=new,
            pending_openings=pending,
            approved_openings=approved,
            rejected_openings=rejected,
            total_views=views,
            total_clicks=clicks
        )
        db.add(stat)
    
    db.commit()
    db.refresh(stat)
    return stat

