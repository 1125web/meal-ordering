# -*- coding: utf-8 -*-
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.path.insert(0, '.')

from app.database import SessionLocal
from app.models.menu import Menu

def add_more_dishes():
    """添加更多贵州特色菜品"""
    db = SessionLocal()
    try:
        # 更多贵州特色菜品
        dishes = [
            # 凉菜
            {
                "name": "酸汤蕨根粉",
                "category": "凉菜",
                "price": 5.5,
                "description": "蕨根粉配酸汤，爽滑开胃",
                "taste_tags": "酸辣,爽滑,开胃",
                "is_available": True,
                "is_recommended": False
            },
            {
                "name": "凉拌折耳根",
                "category": "凉菜",
                "price": 4.5,
                "description": "凉拌折耳根，清脆爽口",
                "taste_tags": "清淡,爽口,特色",
                "is_available": True,
                "is_recommended": False
            },

            # 热菜
            {
                "name": "贵州辣子鸡",
                "category": "热菜",
                "price": 13.0,
                "description": "贵州特色辣子鸡，香辣可口",
                "taste_tags": "香辣,酥脆,特色",
                "is_available": True,
                "is_recommended": True
            },
            {
                "name": "酸汤肥牛",
                "category": "热菜",
                "price": 14.5,
                "description": "酸汤肥牛，酸辣开胃",
                "taste_tags": "酸辣,鲜嫩,开胃",
                "is_available": True,
                "is_recommended": False
            },
            {
                "name": "糟辣鱼",
                "category": "热菜",
                "price": 15.0,
                "description": "糟辣椒烧鱼，贵州传统做法",
                "taste_tags": "酸辣,鲜美,传统",
                "is_available": True,
                "is_recommended": True
            },
            {
                "name": "宫保鸡丁",
                "category": "热菜",
                "price": 11.0,
                "description": "贵州版宫保鸡丁，辣中带甜",
                "taste_tags": "香辣,微甜,经典",
                "is_available": True,
                "is_recommended": False
            },
            {
                "name": "酸菜鱼",
                "category": "热菜",
                "price": 14.0,
                "description": "酸菜鱼，酸辣鲜美",
                "taste_tags": "酸辣,鲜美,开胃",
                "is_available": True,
                "is_recommended": False
            },
            {
                "name": "干锅花菜",
                "category": "热菜",
                "price": 8.0,
                "description": "干锅花菜，香辣下饭",
                "taste_tags": "香辣,下饭,家常",
                "is_available": True,
                "is_recommended": False
            },
            {
                "name": "回锅肉",
                "category": "热菜",
                "price": 10.0,
                "description": "贵州回锅肉，肥而不腻",
                "taste_tags": "香辣,下饭,经典",
                "is_available": True,
                "is_recommended": False
            },

            # 汤品
            {
                "name": "西红柿鸡蛋汤",
                "category": "汤品",
                "price": 3.0,
                "description": "西红柿鸡蛋汤，清淡营养",
                "taste_tags": "清淡,营养,家常",
                "is_available": True,
                "is_recommended": False
            },
            {
                "name": "紫菜蛋花汤",
                "category": "汤品",
                "price": 2.5,
                "description": "紫菜蛋花汤，鲜美可口",
                "taste_tags": "清淡,鲜美,营养",
                "is_available": True,
                "is_recommended": False
            },

            # 主食
            {
                "name": "贵州米粉",
                "category": "主食",
                "price": 4.0,
                "description": "贵州米粉，细腻爽滑",
                "taste_tags": "细腻,爽滑,传统",
                "is_available": True,
                "is_recommended": False
            },
            {
                "name": "豆花面",
                "category": "主食",
                "price": 5.0,
                "description": "豆花面，豆花配面条",
                "taste_tags": "清淡,爽滑,特色",
                "is_available": True,
                "is_recommended": False
            },
            {
                "name": "糯米饭",
                "category": "主食",
                "price": 3.5,
                "description": "贵州糯米饭，软糯香甜",
                "taste_tags": "软糯,香甜,传统",
                "is_available": True,
                "is_recommended": False
            },
            {
                "name": "土豆饭",
                "category": "主食",
                "price": 3.0,
                "description": "土豆饭，土豆配米饭",
                "taste_tags": "清淡,家常,实惠",
                "is_available": True,
                "is_recommended": False
            },

            # 饮品
            {
                "name": "酸梅汤",
                "category": "饮品",
                "price": 2.0,
                "description": "酸梅汤，酸甜解暑",
                "taste_tags": "酸甜,解暑,传统",
                "is_available": True,
                "is_recommended": False
            },
            {
                "name": "绿豆汤",
                "category": "饮品",
                "price": 2.0,
                "description": "绿豆汤，清热解毒",
                "taste_tags": "清淡,解暑,营养",
                "is_available": True,
                "is_recommended": False
            },
        ]

        # 添加菜品
        added_count = 0
        for dish_data in dishes:
            # 检查是否已存在
            existing = db.query(Menu).filter(Menu.name == dish_data["name"]).first()
            if not existing:
                dish = Menu(**dish_data)
                db.add(dish)
                added_count += 1
                print(f"[OK] {dish_data['name']} - {dish_data['price']}")
            else:
                print(f"[EXISTS] {dish_data['name']}")

        db.commit()
        print(f"\n[SUCCESS] Added {added_count} more dishes!")

        # 显示总数
        total = db.query(Menu).count()
        print(f"[INFO] Total dishes in database: {total}")

    except Exception as e:
        print(f"[ERROR] {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    add_more_dishes()
