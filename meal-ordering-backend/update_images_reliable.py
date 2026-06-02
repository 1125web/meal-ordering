# -*- coding: utf-8 -*-
"""更新菜品图片 - 使用可靠的图片源"""
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.path.insert(0, '.')

from app.database import SessionLocal
from app.models.menu import Menu

# 使用更可靠的图片源（Unsplash、Pexels等免费图片）
RELIABLE_IMAGES = {
    # 凉菜 - 使用沙拉和凉菜图片
    "折耳根": "https://images.unsplash.com/photo-1546069901-ba9599a7e638?w=400&h=300&fit=crop",
    "凉拌折耳根": "https://images.unsplash.com/photo-1546069901-ba9599a7e638?w=400&h=300&fit=crop",
    "红油米豆腐": "https://images.unsplash.com/photo-1565299624946-b28f40a0ae38?w=400&h=300&fit=crop",
    "凉拌丝娃娃": "https://images.unsplash.com/photo-1512058564366-18510be2db19?w=400&h=300&fit=crop",
    "酸汤蕨根粉": "https://images.unsplash.com/photo-1546069901-ba9599a7e638?w=400&h=300&fit=crop",

    # 热菜 - 使用鱼类和鸡肉图片
    "酸汤鱼": "https://images.unsplash.com/photo-1534422298391-e4f8c172dddb?w=400&h=300&fit=crop",
    "辣子鸡": "https://images.unsplash.com/photo-1606491956689-2ea866880049?w=400&h=300&fit=crop",
    "贵州辣子鸡": "https://images.unsplash.com/photo-1606491956689-2ea866880049?w=400&h=300&fit=crop",
    "酸汤肥牛": "https://images.unsplash.com/photo-1544025162-d76694265947?w=400&h=300&fit=crop",
    "糟辣脆皮鱼": "https://images.unsplash.com/photo-1519708227418-c8fd9a32b7a2?w=400&h=300&fit=crop",
    "鸡辣角": "https://images.unsplash.com/photo-1598515214211-89d3c73ae83b?w=400&h=300&fit=crop",
    "宫保鸡丁": "https://images.unsplash.com/photo-1525755662778-989d0524087e?w=400&h=300&fit=crop",
    "糟辣鱼": "https://images.unsplash.com/photo-1559339352-11d035aa65de?w=400&h=300&fit=crop",
    "酸菜鱼": "https://images.unsplash.com/photo-1534422298391-e4f8c172dddb?w=400&h=300&fit=crop",
    "干锅花菜": "https://images.unsplash.com/photo-1512058564366-18510be2db19?w=400&h=300&fit=crop",
    "回锅肉": "https://images.unsplash.com/photo-1544025162-d76694265947?w=400&h=300&fit=crop",

    # 汤品 - 使用汤类图片
    "酸汤": "https://images.unsplash.com/photo-1547592166-23ac45744acd?w=400&h=300&fit=crop",
    "豆花汤": "https://images.unsplash.com/photo-1547592166-23ac45744acd?w=400&h=300&fit=crop",
    "西红柿鸡蛋汤": "https://images.unsplash.com/photo-1547592166-23ac45744acd?w=400&h=300&fit=crop",
    "紫菜蛋花汤": "https://images.unsplash.com/photo-1547592166-23ac45744acd?w=400&h=300&fit=crop",

    # 主食 - 使用面条和米饭图片
    "肠旺面": "https://images.unsplash.com/photo-1555126634-323283e090fa?w=400&h=300&fit=crop",
    "花溪牛肉粉": "https://images.unsplash.com/photo-1569718212165-3a8278d5f624?w=400&h=300&fit=crop",
    "贵阳米粉": "https://images.unsplash.com/photo-1569718212165-3a8278d5f624?w=400&h=300&fit=crop",
    "豆花饭": "https://images.unsplash.com/photo-1512058564366-18510be2db19?w=400&h=300&fit=crop",
    "恋爱豆腐果": "https://images.unsplash.com/photo-1546069901-ba9599a7e638?w=400&h=300&fit=crop",
    "黄粑": "https://images.unsplash.com/photo-1558618666-fcd25c85f82e?w=400&h=300&fit=crop",
    "豆沙窝": "https://images.unsplash.com/photo-1558618666-fcd25c85f82e?w=400&h=300&fit=crop",
    "贵州米粉": "https://images.unsplash.com/photo-1569718212165-3a8278d5f624?w=400&h=300&fit=crop",
    "豆花面": "https://images.unsplash.com/photo-1555126634-323283e090fa?w=400&h=300&fit=crop",
    "糯米饭": "https://images.unsplash.com/photo-1512058564366-18510be2db19?w=400&h=300&fit=crop",
    "土豆饭": "https://images.unsplash.com/photo-1512058564366-18510be2db19?w=400&h=300&fit=crop",

    # 饮品 - 使用饮料图片
    "刺梨汁": "https://images.unsplash.com/photo-1544145945-f90425340c7e?w=400&h=300&fit=crop",
    "杨梅汤": "https://images.unsplash.com/photo-1544145945-f90425340c7e?w=400&h=300&fit=crop",
    "酸梅汤": "https://images.unsplash.com/photo-1544145945-f90425340c7e?w=400&h=300&fit=crop",
    "绿豆汤": "https://images.unsplash.com/photo-1544145945-f90425340c7e?w=400&h=300&fit=crop",
}

def update_reliable_images():
    """更新菜品图片为可靠的图片源"""
    db = SessionLocal()
    try:
        updated_count = 0
        for dish_name, image_url in RELIABLE_IMAGES.items():
            menu = db.query(Menu).filter(Menu.name == dish_name).first()
            if menu:
                menu.image_url = image_url
                updated_count += 1
                print(f"[OK] {dish_name}")
            else:
                print(f"[SKIP] {dish_name} - not found")

        db.commit()
        print(f"\n[SUCCESS] Updated {updated_count} dish images with reliable URLs")

    except Exception as e:
        print(f"[ERROR] {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    update_reliable_images()
