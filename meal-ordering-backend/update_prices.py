# -*- coding: utf-8 -*-
"""更新菜品价格，将所有价格降低一半"""
import sys
sys.path.insert(0, '.')

from app.database import SessionLocal, engine, Base
from app.models.menu import Menu

def update_prices():
    """更新所有菜品价格"""
    db = SessionLocal()
    try:
        # 获取所有菜品
        menus = db.query(Menu).all()

        print(f"Found {len(menus)} menu items")

        # 更新价格
        for menu in menus:
            old_price = menu.price
            new_price = round(old_price / 2, 2)
            menu.price = new_price
            print(f"{menu.name}: {old_price} -> {new_price}")

        # 提交更改
        db.commit()
        print("\nPrice update completed!")

    except Exception as e:
        print(f"Update failed: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    update_prices()
