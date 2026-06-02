from sqlalchemy.orm import Session
from sqlalchemy import or_
from typing import List, Optional
from ..models.menu import Menu
from ..schemas.menu import MenuCreate, MenuUpdate

class MenuService:
    """菜单服务"""

    @staticmethod
    def get_menus(
        db: Session,
        page: int = 1,
        page_size: int = 20,
        category: Optional[str] = None,
        keyword: Optional[str] = None,
        is_available: bool = True
    ) -> tuple[List[Menu], int]:
        """获取菜单列表"""
        query = db.query(Menu)

        # 筛选条件
        if category:
            query = query.filter(Menu.category == category)
        if keyword:
            query = query.filter(
                or_(
                    Menu.name.contains(keyword),
                    Menu.description.contains(keyword),
                    Menu.taste_tags.contains(keyword)
                )
            )
        if is_available is not None:
            query = query.filter(Menu.is_available == is_available)

        # 总数
        total = query.count()

        # 分页
        menus = query.offset((page - 1) * page_size).limit(page_size).all()

        return menus, total

    @staticmethod
    def get_menu_by_id(db: Session, menu_id: int) -> Optional[Menu]:
        """根据ID获取菜单"""
        return db.query(Menu).filter(Menu.id == menu_id).first()

    @staticmethod
    def get_recommended_menus(db: Session, limit: int = 10) -> List[Menu]:
        """获取推荐菜品"""
        return db.query(Menu).filter(
            Menu.is_recommended == True,
            Menu.is_available == True
        ).limit(limit).all()

    @staticmethod
    def get_categories(db: Session) -> List[str]:
        """获取所有分类"""
        categories = db.query(Menu.category).distinct().all()
        return [cat[0] for cat in categories]

    @staticmethod
    def create_menu(db: Session, menu_data: MenuCreate) -> Menu:
        """创建菜品"""
        menu = Menu(**menu_data.model_dump())
        db.add(menu)
        db.commit()
        db.refresh(menu)
        return menu

    @staticmethod
    def update_menu(db: Session, menu_id: int, menu_data: MenuUpdate) -> Optional[Menu]:
        """更新菜品"""
        menu = db.query(Menu).filter(Menu.id == menu_id).first()
        if not menu:
            return None

        update_data = menu_data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(menu, field, value)

        db.commit()
        db.refresh(menu)
        return menu

    @staticmethod
    def delete_menu(db: Session, menu_id: int) -> bool:
        """删除菜品"""
        menu = db.query(Menu).filter(Menu.id == menu_id).first()
        if not menu:
            return False

        db.delete(menu)
        db.commit()
        return True
