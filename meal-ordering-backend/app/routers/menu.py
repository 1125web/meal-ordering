from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from ..database import get_db
from ..schemas.menu import MenuCreate, MenuUpdate, MenuResponse, MenuListResponse
from ..services.menu_service import MenuService

router = APIRouter(prefix="/api/menus", tags=["菜单"])

@router.get("/", response_model=MenuListResponse)
async def get_menus(
    page: int = Query(1, ge=1, description="页码"),
    page_size: int = Query(20, ge=1, le=100, description="每页数量"),
    category: Optional[str] = Query(None, description="菜品分类"),
    keyword: Optional[str] = Query(None, description="搜索关键词"),
    db: Session = Depends(get_db)
):
    """获取菜单列表"""
    menus, total = MenuService.get_menus(
        db, page=page, page_size=page_size,
        category=category, keyword=keyword
    )
    return MenuListResponse(
        items=[MenuResponse.from_orm(menu) for menu in menus],
        total=total,
        page=page,
        page_size=page_size
    )

@router.get("/categories", response_model=List[str])
async def get_categories(db: Session = Depends(get_db)):
    """获取所有菜品分类"""
    return MenuService.get_categories(db)

@router.get("/recommended", response_model=List[MenuResponse])
async def get_recommended_menus(
    limit: int = Query(10, ge=1, le=50, description="数量限制"),
    db: Session = Depends(get_db)
):
    """获取推荐菜品"""
    menus = MenuService.get_recommended_menus(db, limit=limit)
    return [MenuResponse.from_orm(menu) for menu in menus]

@router.get("/{menu_id}", response_model=MenuResponse)
async def get_menu(menu_id: int, db: Session = Depends(get_db)):
    """根据ID获取菜品"""
    menu = MenuService.get_menu_by_id(db, menu_id)
    if not menu:
        raise HTTPException(status_code=404, detail="菜品不存在")
    return MenuResponse.from_orm(menu)

@router.post("/", response_model=MenuResponse)
async def create_menu(menu_data: MenuCreate, db: Session = Depends(get_db)):
    """创建菜品"""
    menu = MenuService.create_menu(db, menu_data)
    return MenuResponse.from_orm(menu)

@router.put("/{menu_id}", response_model=MenuResponse)
async def update_menu(
    menu_id: int,
    menu_data: MenuUpdate,
    db: Session = Depends(get_db)
):
    """更新菜品"""
    menu = MenuService.update_menu(db, menu_id, menu_data)
    if not menu:
        raise HTTPException(status_code=404, detail="菜品不存在")
    return MenuResponse.from_orm(menu)

@router.delete("/{menu_id}")
async def delete_menu(menu_id: int, db: Session = Depends(get_db)):
    """删除菜品"""
    success = MenuService.delete_menu(db, menu_id)
    if not success:
        raise HTTPException(status_code=404, detail="菜品不存在")
    return {"message": "删除成功"}
