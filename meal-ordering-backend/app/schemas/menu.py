from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime

class MenuBase(BaseModel):
    """菜单基础模式"""
    name: str = Field(..., min_length=1, max_length=100, description="菜品名称")
    category: str = Field(..., description="菜品分类")
    price: float = Field(..., gt=0, description="价格")
    description: Optional[str] = Field(None, description="菜品描述")
    image_url: Optional[str] = Field(None, description="图片URL")
    taste_tags: Optional[str] = Field(None, description="口味标签")
    is_available: bool = Field(True, description="是否可用")
    is_recommended: bool = Field(False, description="是否推荐")

class MenuCreate(MenuBase):
    """创建菜单"""
    pass

class MenuUpdate(BaseModel):
    """更新菜单"""
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    category: Optional[str] = None
    price: Optional[float] = Field(None, gt=0)
    description: Optional[str] = None
    image_url: Optional[str] = None
    taste_tags: Optional[str] = None
    is_available: Optional[bool] = None
    is_recommended: Optional[bool] = None

class MenuResponse(MenuBase):
    """菜单响应"""
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True

class MenuListResponse(BaseModel):
    """菜单列表响应"""
    items: List[MenuResponse]
    total: int
    page: int
    page_size: int
