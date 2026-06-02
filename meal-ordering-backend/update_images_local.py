# -*- coding: utf-8 -*-
"""更新菜品图片 - 使用本地图片"""
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.path.insert(0, '.')

from app.database import SessionLocal
from app.models.menu import Menu

# 本地图片路径
LOCAL_IMAGES = {
    # 凉菜
    "折耳根": "/images/dishes/zhe-er-gen.jpg",
    "凉拌折耳根": "/images/dishes/zhe-er-gen.jpg",
    "红油米豆腐": "/images/dishes/zhe-er-gen.jpg",
    "凉拌丝娃娃": "/images/dishes/zhe-er-gen.jpg",
    "酸汤蕨根粉": "/images/dishes/zhe-er-gen.jpg",

    # 热菜
    "酸汤鱼": "/images/dishes/suan-tang-yu.jpg",
    "辣子鸡": "/images/dishes/la-zi-ji.jpg",
    "贵州辣子鸡": "/images/dishes/la-zi-ji.jpg",
    "酸汤肥牛": "/images/dishes/suan-tang-yu.jpg",
    "糟辣脆皮鱼": "/images/dishes/suan-tang-yu.jpg",
    "鸡辣角": "/images/dishes/la-zi-ji.jpg",
    "宫保鸡丁": "/images/dishes/la-zi-ji.jpg",
    "糟辣鱼": "/images/dishes/suan-tang-yu.jpg",
    "酸菜鱼": "/images/dishes/suan-tang-yu.jpg",
    "干锅花菜": "/images/dishes/la-zi-ji.jpg",
    "回锅肉": "/images/dishes/la-zi-ji.jpg",

    # 汤品
    "酸汤": "/images/dishes/suan-tang-yu.jpg",
    "豆花汤": "/images/dishes/suan-tang-yu.jpg",
    "西红柿鸡蛋汤": "/images/dishes/suan-tang-yu.jpg",
    "紫菜蛋花汤": "/images/dishes/suan-tang-yu.jpg",

    # 主食
    "肠旺面": "/images/dishes/chang-wang-mian.jpg",
    "花溪牛肉粉": "/images/dishes/hua-xi-niu-rou-fen.jpg",
    "贵阳米粉": "/images/dishes/hua-xi-niu-rou-fen.jpg",
    "豆花饭": "/images/dishes/chang-wang-mian.jpg",
    "恋爱豆腐果": "/images/dishes/chang-wang-mian.jpg",
    "黄粑": "/images/dishes/chang-wang-mian.jpg",
    "豆沙窝": "/images/dishes/chang-wang-mian.jpg",
    "贵州米粉": "/images/dishes/hua-xi-niu-rou-fen.jpg",
    "豆花面": "/images/dishes/chang-wang-mian.jpg",
    "糯米饭": "/images/dishes/chang-wang-mian.jpg",
    "土豆饭": "/images/dishes/chang-wang-mian.jpg",

    # 饮品
    "刺梨汁": "/images/dishes/zhe-er-gen.jpg",
    "杨梅汤": "/images/dishes/zhe-er-gen.jpg",
    "酸梅汤": "/images/dishes/zhe-er-gen.jpg",
    "绿豆汤": "/images/dishes/zhe-er-gen.jpg",
}

def update_local_images():
    """更新菜品图片为本地路径"""
    db = SessionLocal()
    try:
        updated_count = 0
        for dish_name, image_path in LOCAL_IMAGES.items():
            menu = db.query(Menu).filter(Menu.name == dish_name).first()
            if menu:
                menu.image_url = image_path
                updated_count += 1
                print(f"[OK] {dish_name}")
            else:
                print(f"[SKIP] {dish_name} - not found")

        db.commit()
        print(f"\n[SUCCESS] Updated {updated_count} dish images with local paths")

    except Exception as e:
        print(f"[ERROR] {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    update_local_images()
