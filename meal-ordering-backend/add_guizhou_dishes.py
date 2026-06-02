# -*- coding: utf-8 -*-
"""Add Guizhou Guiyang local dishes"""
import sys
sys.path.insert(0, '.')

from app.database import SessionLocal, engine, Base
from app.models.menu import Menu

def add_guizhou_dishes():
    """Add Guizhou Guiyang local dishes"""
    db = SessionLocal()
    try:
        # Guizhou special dishes data (Chinese names)
        dishes = [
            # Cold dishes
            {
                "name": "折耳根",
                "category": "凉菜",
                "price": 4.0,
                "description": "贵州特色凉菜，清脆爽口，开胃消食",
                "taste_tags": "清淡,爽口,特色",
                "is_available": True,
                "is_recommended": True
            },
            {
                "name": "红油米豆腐",
                "category": "凉菜",
                "price": 5.0,
                "description": "贵阳传统小吃，红油香辣，口感滑嫩",
                "taste_tags": "香辣,滑嫩,传统",
                "is_available": True,
                "is_recommended": False
            },
            {
                "name": "凉拌丝娃娃",
                "category": "凉菜",
                "price": 6.0,
                "description": "贵州特色小吃，蔬菜丝搭配特制蘸水",
                "taste_tags": "清淡,爽口,特色",
                "is_available": True,
                "is_recommended": True
            },

            # Hot dishes
            {
                "name": "酸汤鱼",
                "category": "热菜",
                "price": 15.0,
                "description": "贵州招牌菜，酸辣鲜香，鱼肉鲜嫩",
                "taste_tags": "酸辣,鲜香,招牌",
                "is_available": True,
                "is_recommended": True
            },
            {
                "name": "辣子鸡",
                "category": "热菜",
                "price": 12.0,
                "description": "贵阳经典菜，鸡肉酥脆，辣椒香浓",
                "taste_tags": "麻辣,香脆,经典",
                "is_available": True,
                "is_recommended": True
            },
            {
                "name": "酸汤肥牛",
                "category": "热菜",
                "price": 14.0,
                "description": "酸汤开胃，肥牛鲜嫩，配菜丰富",
                "taste_tags": "酸辣,鲜嫩,开胃",
                "is_available": True,
                "is_recommended": False
            },
            {
                "name": "糟辣脆皮鱼",
                "category": "热菜",
                "price": 13.0,
                "description": "贵州特色鱼菜，外皮酥脆，糟辣入味",
                "taste_tags": "香辣,酥脆,特色",
                "is_available": True,
                "is_recommended": True
            },
            {
                "name": "鸡辣角",
                "category": "热菜",
                "price": 11.0,
                "description": "贵阳家常菜，鸡肉与辣椒的完美结合",
                "taste_tags": "香辣,家常,下饭",
                "is_available": True,
                "is_recommended": False
            },
            {
                "name": "宫保鸡丁",
                "category": "热菜",
                "price": 10.0,
                "description": "贵州风味宫保鸡丁，辣中带甜",
                "taste_tags": "香辣,微甜,经典",
                "is_available": True,
                "is_recommended": False
            },
            {
                "name": "糟辣鱼",
                "category": "热菜",
                "price": 14.0,
                "description": "贵州传统鱼菜，糟辣椒的独特风味",
                "taste_tags": "酸辣,鲜美,传统",
                "is_available": True,
                "is_recommended": False
            },

            # Soups
            {
                "name": "酸汤",
                "category": "汤品",
                "price": 4.0,
                "description": "贵州特色酸汤，开胃消食",
                "taste_tags": "酸爽,开胃,特色",
                "is_available": True,
                "is_recommended": True
            },
            {
                "name": "豆花汤",
                "category": "汤品",
                "price": 3.5,
                "description": "嫩滑豆花，清淡可口",
                "taste_tags": "清淡,嫩滑,营养",
                "is_available": True,
                "is_recommended": False
            },

            # Staples
            {
                "name": "肠旺面",
                "category": "主食",
                "price": 5.0,
                "description": "贵阳特色面食，肠旺血嫩，面条劲道",
                "taste_tags": "香辣,劲道,招牌",
                "is_available": True,
                "is_recommended": True
            },
            {
                "name": "花溪牛肉粉",
                "category": "主食",
                "price": 5.5,
                "description": "贵州著名米粉，汤鲜肉嫩",
                "taste_tags": "鲜香,嫩滑,著名",
                "is_available": True,
                "is_recommended": True
            },
            {
                "name": "贵阳米粉",
                "category": "主食",
                "price": 4.5,
                "description": "贵阳本地米粉，口感细腻",
                "taste_tags": "细腻,鲜香,传统",
                "is_available": True,
                "is_recommended": False
            },
            {
                "name": "豆花饭",
                "category": "主食",
                "price": 4.0,
                "description": "贵阳家常饭，豆花配蘸水",
                "taste_tags": "清淡,家常,实惠",
                "is_available": True,
                "is_recommended": False
            },
            {
                "name": "恋爱豆腐果",
                "category": "主食",
                "price": 3.0,
                "description": "贵阳特色小吃，外脆里嫩，蘸水香辣",
                "taste_tags": "香脆,特色,小吃",
                "is_available": True,
                "is_recommended": True
            },
            {
                "name": "黄粑",
                "category": "主食",
                "price": 2.5,
                "description": "贵州传统糕点，香甜软糯",
                "taste_tags": "香甜,软糯,传统",
                "is_available": True,
                "is_recommended": False
            },
            {
                "name": "豆沙窝",
                "category": "主食",
                "price": 2.0,
                "description": "贵阳传统小吃，外皮酥脆，豆沙香甜",
                "taste_tags": "香甜,酥脆,传统",
                "is_available": True,
                "is_recommended": False
            },

            # Drinks
            {
                "name": "刺梨汁",
                "category": "饮品",
                "price": 3.0,
                "description": "贵州特色果汁，酸甜可口，富含维C",
                "taste_tags": "酸甜,营养,特色",
                "is_available": True,
                "is_recommended": True
            },
            {
                "name": "杨梅汤",
                "category": "饮品",
                "price": 2.5,
                "description": "贵阳传统饮品，酸甜解暑",
                "taste_tags": "酸甜,解暑,传统",
                "is_available": True,
                "is_recommended": False
            },
        ]

        # Add dishes
        added_count = 0
        for dish_data in dishes:
            # Check if exists
            existing = db.query(Menu).filter(Menu.name == dish_data["name"]).first()
            if not existing:
                dish = Menu(**dish_data)
                db.add(dish)
                added_count += 1
                print(f"[OK] {dish_data['name']} - {dish_data['price']}")
            else:
                print(f"[EXISTS] {dish_data['name']}")

        db.commit()
        print(f"\n[SUCCESS] Added {added_count} Guizhou dishes!")

    except Exception as e:
        print(f"Error: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    add_guizhou_dishes()
