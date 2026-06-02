from sqlalchemy import Column, Integer, String, Float, DateTime, Text, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from ..database import Base

class Order(Base):
    """订单模型"""
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    order_no = Column(String(50), unique=True, nullable=False, index=True, comment="订单号")
    total_amount = Column(Float, nullable=False, comment="总金额")
    people_count = Column(Integer, comment="用餐人数")
    dining_time = Column(DateTime, comment="用餐时间")
    status = Column(String(20), default="pending", comment="订单状态：pending, confirmed, preparing, completed")
    remark = Column(Text, comment="订单备注")
    contact_name = Column(String(50), comment="联系人姓名")
    contact_phone = Column(String(20), comment="联系电话")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # 关联订单详情
    items = relationship("OrderItem", back_populates="order", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Order(id={self.id}, order_no='{self.order_no}', total_amount={self.total_amount})>"

class OrderItem(Base):
    """订单详情模型"""
    __tablename__ = "order_items"

    id = Column(Integer, primary_key=True, index=True)
    order_id = Column(Integer, ForeignKey("orders.id"), nullable=False)
    menu_id = Column(Integer, ForeignKey("menus.id"), nullable=False)
    quantity = Column(Integer, nullable=False, comment="数量")
    price = Column(Float, nullable=False, comment="单价")
    subtotal = Column(Float, nullable=False, comment="小计")
    remark = Column(String(200), comment="备注：少辣、不要香菜等")

    # 关联关系
    order = relationship("Order", back_populates="items")
    menu = relationship("Menu")

    def __repr__(self):
        return f"<OrderItem(id={self.id}, menu_id={self.menu_id}, quantity={self.quantity})>"
