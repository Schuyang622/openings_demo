"""
CRUD操作 - 机会管理
目的：提供机会相关的数据库操作函数
功能：
  - 机会的增删改查
  - 机会筛选和分页
  - 机会审核
  - 统计更新
"""
from typing import Optional, List, Tuple
from datetime import datetime
from sqlalchemy.orm import Session
from sqlalchemy import or_, and_, desc, asc, func
from app.models import Opening, OpeningStatus, OpeningType, User
from app.schemas import OpeningCreate, OpeningUpdate, OpeningFilter


def get_opening_by_id(db: Session, opening_id: int) -> Optional[Opening]:
    """
    根据ID获取机会
    
    核心功能：查询单个机会的详细信息
    执行步骤：
      1. 查询机会及关联的作者信息
      2. 返回机会对象
    
    参数说明：
      db: 数据库会话
      opening_id: 机会ID
    
    Return: Opening对象或None
    """
    return db.query(Opening).filter(Opening.id == opening_id).first()


def get_openings(
    db: Session,
    filter_params: OpeningFilter,
    status_filter: Optional[OpeningStatus] = OpeningStatus.approved
) -> Tuple[List[Opening], int]:
    """
    获取机会列表（带筛选和分页）
    
    核心功能：根据筛选条件查询机会列表
    执行步骤：
      1. 构建基础查询
      2. 应用筛选条件（类型、地点、领域等）
      3. 应用搜索关键词（全文搜索）
      4. 应用排序
      5. 计算总数
      6. 应用分页
      7. 返回结果列表和总数
    
    参数说明：
      db: 数据库会话
      filter_params: 筛选参数对象
      status_filter: 状态筛选（默认只返回已批准的）
    
    Return: (机会列表, 总数)的元组
    """
    query = db.query(Opening)
    
    # 状态筛选
    if status_filter:
        query = query.filter(Opening.status == status_filter)
    
    # 如果明确指定了status参数，覆盖默认值
    if filter_params.status:
        query = query.filter(Opening.status == filter_params.status)
    
    # 类型筛选
    if filter_params.type:
        query = query.filter(Opening.type == filter_params.type)
    
    # 地点筛选（模糊匹配）
    if filter_params.location:
        query = query.filter(Opening.location.like(f"%{filter_params.location}%"))
    
    # 研究领域筛选
    if filter_params.research_field:
        query = query.filter(Opening.research_field == filter_params.research_field)
    
    # 融资轮次筛选
    if filter_params.funding_stage:
        query = query.filter(Opening.funding_stage == filter_params.funding_stage)
    
    # 搜索关键词（匹配标题、公司名、描述）
    if filter_params.search:
        search_term = f"%{filter_params.search}%"
        query = query.filter(
            or_(
                Opening.position_title.like(search_term),
                Opening.company_name.like(search_term),
                Opening.description.like(search_term)
            )
        )
    
    # 计算总数
    total = query.count()
    
    # 排序
    if filter_params.sort_order == "desc":
        order_func = desc
    else:
        order_func = asc
    
    sort_column = getattr(Opening, filter_params.sort_by, Opening.created_at)
    query = query.order_by(order_func(sort_column))
    
    # 分页
    offset = (filter_params.page - 1) * filter_params.page_size
    query = query.offset(offset).limit(filter_params.page_size)
    
    return query.all(), total


def create_opening(db: Session, opening: OpeningCreate, author_id: int) -> Opening:
    """
    创建新机会
    
    核心功能：发布新的机会信息
    执行步骤：
      1. 创建Opening对象
      2. 设置作者ID
      3. 设置初始状态为pending
      4. 保存到数据库
      5. 返回创建的机会
    
    参数说明：
      db: 数据库会话
      opening: 机会创建数据
      author_id: 发布者用户ID
    
    Return: 创建的Opening对象
    """
    db_opening = Opening(
        **opening.model_dump(),
        author_id=author_id,
        status=OpeningStatus.pending
    )
    db.add(db_opening)
    db.commit()
    db.refresh(db_opening)
    return db_opening


def update_opening(
    db: Session,
    opening_id: int,
    opening_update: OpeningUpdate
) -> Optional[Opening]:
    """
    更新机会信息
    
    核心功能：修改机会的详细信息
    执行步骤：
      1. 查询机会
      2. 更新提供的字段
      3. 保存并返回
    
    参数说明：
      db: 数据库会话
      opening_id: 机会ID
      opening_update: 要更新的字段
    
    Return: 更新后的Opening对象或None
    """
    db_opening = get_opening_by_id(db, opening_id)
    if not db_opening:
        return None
    
    update_data = opening_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_opening, field, value)
    
    db.commit()
    db.refresh(db_opening)
    return db_opening


def delete_opening(db: Session, opening_id: int) -> bool:
    """
    删除机会
    
    核心功能：从数据库中删除机会
    
    参数说明：
      db: 数据库会话
      opening_id: 机会ID
    
    Return: 成功返回True，失败返回False
    """
    db_opening = get_opening_by_id(db, opening_id)
    if not db_opening:
        return False
    
    db.delete(db_opening)
    db.commit()
    return True


def approve_opening(db: Session, opening_id: int, reviewer_id: int) -> Optional[Opening]:
    """
    批准机会
    
    核心功能：管理员审核通过机会
    执行步骤：
      1. 查询机会
      2. 更新状态为approved
      3. 记录审核人和审核时间
      4. 保存并返回
    
    参数说明：
      db: 数据库会话
      opening_id: 机会ID
      reviewer_id: 审核人ID
    
    Return: 更新后的Opening对象或None
    """
    db_opening = get_opening_by_id(db, opening_id)
    if not db_opening:
        return None
    
    db_opening.status = OpeningStatus.approved
    db_opening.reviewed_by = reviewer_id
    db_opening.reviewed_at = datetime.utcnow()
    db_opening.reject_reason = None
    
    db.commit()
    db.refresh(db_opening)
    return db_opening


def reject_opening(
    db: Session,
    opening_id: int,
    reviewer_id: int,
    reason: str
) -> Optional[Opening]:
    """
    拒绝机会
    
    核心功能：管理员审核拒绝机会
    执行步骤：
      1. 查询机会
      2. 更新状态为rejected
      3. 记录审核人、审核时间和拒绝原因
      4. 保存并返回
    
    参数说明：
      db: 数据库会话
      opening_id: 机会ID
      reviewer_id: 审核人ID
      reason: 拒绝原因
    
    Return: 更新后的Opening对象或None
    """
    db_opening = get_opening_by_id(db, opening_id)
    if not db_opening:
        return None
    
    db_opening.status = OpeningStatus.rejected
    db_opening.reviewed_by = reviewer_id
    db_opening.reviewed_at = datetime.utcnow()
    db_opening.reject_reason = reason
    
    db.commit()
    db.refresh(db_opening)
    return db_opening


def increment_view_count(db: Session, opening_id: int) -> bool:
    """
    增加浏览次数
    
    核心功能：原子性地增加机会的浏览计数
    
    参数说明：
      db: 数据库会话
      opening_id: 机会ID
    
    Return: 成功返回True
    """
    db.query(Opening).filter(Opening.id == opening_id).update(
        {Opening.view_count: Opening.view_count + 1}
    )
    db.commit()
    return True


def increment_click_count(db: Session, opening_id: int) -> bool:
    """
    增加点击次数
    
    核心功能：原子性地增加机会的点击计数
    
    参数说明：
      db: 数据库会话
      opening_id: 机会ID
    
    Return: 成功返回True
    """
    db.query(Opening).filter(Opening.id == opening_id).update(
        {Opening.click_count: Opening.click_count + 1}
    )
    db.commit()
    return True


def get_openings_by_author(db: Session, author_id: int) -> List[Opening]:
    """
    获取指定作者的所有机会
    
    核心功能：查询某个用户发布的所有机会
    
    参数说明：
      db: 数据库会话
      author_id: 作者用户ID
    
    Return: Opening对象列表
    """
    return db.query(Opening).filter(Opening.author_id == author_id).all()

