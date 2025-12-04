"""Pydantic Schemas初始化"""
from .user import (
    UserCreate,
    UserLogin,
    UserUpdate,
    UserResponse,
    UserBrief,
    Token,
    TokenData
)
from .opening import (
    OpeningCreate,
    OpeningUpdate,
    OpeningResponse,
    OpeningListItem,
    OpeningFilter,
    OpeningApprove,
    OpeningReject,
    OpeningListResponse
)
from .statistics import (
    DashboardStats,
    OpeningStats,
    DailyStatistics,
    ViewRecord,
    ClickRecord,
    AuditLogResponse
)
from .common import (
    ResponseModel,
    ErrorResponse,
    MessageResponse
)

__all__ = [
    # User schemas
    "UserCreate",
    "UserLogin",
    "UserUpdate",
    "UserResponse",
    "UserBrief",
    "Token",
    "TokenData",
    # Opening schemas
    "OpeningCreate",
    "OpeningUpdate",
    "OpeningResponse",
    "OpeningListItem",
    "OpeningFilter",
    "OpeningApprove",
    "OpeningReject",
    "OpeningListResponse",
    # Statistics schemas
    "DashboardStats",
    "OpeningStats",
    "DailyStatistics",
    "ViewRecord",
    "ClickRecord",
    "AuditLogResponse",
    # Common schemas
    "ResponseModel",
    "ErrorResponse",
    "MessageResponse"
]

