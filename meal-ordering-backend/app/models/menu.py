from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, Text
from sqlalchemy.sql import func
from ..database import Base

class Menu(Base):
    """菜单模型"""
    __tablename__ = "menus"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False, comment="菜品名称")
    category = Column(String(50), nullable=False, comment="菜品分类：凉菜、热菜、汤品、主食、饮品")
    price = Column(Float, nullable=False, comment="价格")
    description = Column(Text, comment="菜品描述")
    image_url = Column(String(255), comment="图片URL")
    taste_tags = Column(String(200), comment="口味标签：辣、甜、酸等，逗号分隔")
    is_available = Column(Boolean, default=True, comment="是否可用")
    is_recommended = Column(Boolean, default=False, comment="是否推荐")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    def __repr__(self):
        return f"<Menu(id={self.id}, name='{self.name}', price={self.price})>"
