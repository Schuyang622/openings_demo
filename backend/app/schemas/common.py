"""
Pydantic Schemas - 通用响应模型
目的：定义标准化的API响应格式
功能：提供统一的成功和错误响应结构
"""
from typing import Optional, Any, Generic, TypeVar
from pydantic import BaseModel, Field

T = TypeVar("T")


class ResponseModel(BaseModel, Generic[T]):
    """
    标准响应模型
    
    目的：提供统一的API响应格式
    参数说明：
      - code: 业务状态码（200表示成功）
      - message: 响应消息
      - data: 响应数据（泛型）
    """
    code: int = Field(200, description="业务状态码")
    message: str = Field("success", description="响应消息")
    data: Optional[T] = Field(None, description="响应数据")


class ErrorResponse(BaseModel):
    """
    错误响应模型
    
    目的：提供标准化的错误信息返回
    参数说明：
      - code: 错误状态码
      - message: 错误消息
      - detail: 错误详情（可选）
    """
    code: int = Field(..., description="错误状态码")
    message: str = Field(..., description="错误消息")
    detail: Optional[Any] = Field(None, description="错误详情")


class MessageResponse(BaseModel):
    """
    简单消息响应模型
    
    目的：用于只返回消息的场景
    """
    message: str

