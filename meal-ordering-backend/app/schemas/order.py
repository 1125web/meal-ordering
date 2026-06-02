from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime

class OrderItemBase(BaseModel):
    """订单详情基础模式"""
    menu_id: int = Field(..., description="菜品ID")
    quantity: int = Field(..., gt=0, description="数量")
    price: float = Field(..., gt=0, description="单价")
    subtotal: float = Field(..., gt=0, description="小计")
    remark: Optional[str] = Field(None, max_length=200, description="备注")

class OrderItemCreate(OrderItemBase):
    """创建订单详情"""
    pass

class OrderItemResponse(OrderItemBase):
    """订单详情响应"""
    id: int
    order_id: int

    class Config:
        from_attributes = True

class OrderBase(BaseModel):
    """订单基础模式"""
    total_amount: float = Field(..., gt=0, description="总金额")
    people_count: Optional[int] = Field(None, gt=0, description="用餐人数")
    dining_time: Optional[datetime] = Field(None, description="用餐时间")
    remark: Optional[str] = Field(None, description="订单备注")
    contact_name: Optional[str] = Field(None, max_length=50, description="联系人姓名")
    contact_phone: Optional[str] = Field(None, max_length=20, description="联系电话")

class OrderCreate(OrderBase):
    """创建订单"""
    items: List[OrderItemCreate] = Field(..., min_length=1, description="订单详情列表")

class OrderUpdate(BaseModel):
    """更新订单"""
    status: Optional[str] = Field(None, description="订单状态")
    remark: Optional[str] = None
    contact_name: Optional[str] = None
    contact_phone: Optional[str] = None

class OrderResponse(OrderBase):
    """订单响应"""
    id: int
    order_no: str
    status: str
    items: List[OrderItemResponse]
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True

class OrderListResponse(BaseModel):
    """订单列表响应"""
    items: List[OrderResponse]
    total: int
    page: int
    page_size: int
