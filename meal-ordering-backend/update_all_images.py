# -*- coding: utf-8 -*-
"""更新所有菜品图片 - 使用已验证的URL"""
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.path.insert(0, '.')

from app.database import SessionLocal
from app.models.menu import Menu

# 已验证的贵州菜品图片URL
VERIFIED_IMAGES = {
    "折耳根": "https://ossyun.16rd.cn/data/attachment/forum/202205/19/103148ovbzmxxppxhyubtm.jpg",
    "酸汤鱼": "https://n.sinaimg.cn/sinakd20230120ac/133/w2000h1333/20230120/1712-5902f214ae0f1790a1b076067d7454b7.jpg",
    "辣子鸡": "https://img95.699pic.com/photo/60073/6218.jpg_wh860.jpg",
    "肠旺面": "https://x0.ifengimg.com/ucms/2023_12/AD5E86144AD7CA962895787BE148E16B7EEB39F9_size635_w750_h376.png",
    "花溪牛肉粉": "https://bkimg.cdn.bcebos.com/pic/023b5bb5c9ea15ce36d3d96a85592df33a87e9501405",
}

# 根据菜品类型分配图片
DISH_IMAGE_MAP = {
    # 凉菜 - 使用折耳根图片
    "折耳根": VERIFIED_IMAGES["折耳根"],
    "凉拌折耳根": VERIFIED_IMAGES["折耳根"],
    "红油米豆腐": VERIFIED_IMAGES["折耳根"],
    "凉拌丝娃娃": VERIFIED_IMAGES["折耳根"],
    "酸汤蕨根粉": VERIFIED_IMAGES["折耳根"],

    # 热菜 - 使用酸汤鱼和辣子鸡图片
    "酸汤鱼": VERIFIED_IMAGES["酸汤鱼"],
    "辣子鸡": VERIFIED_IMAGES["辣子鸡"],
    "贵州辣子鸡": VERIFIED_IMAGES["辣子鸡"],
    "酸汤肥牛": VERIFIED_IMAGES["酸汤鱼"],
    "糟辣脆皮鱼": VERIFIED_IMAGES["酸汤鱼"],
    "鸡辣角": VERIFIED_IMAGES["辣子鸡"],
    "宫保鸡丁": VERIFIED_IMAGES["辣子鸡"],
    "糟辣鱼": VERIFIED_IMAGES["酸汤鱼"],
    "酸菜鱼": VERIFIED_IMAGES["酸汤鱼"],
    "干锅花菜": VERIFIED_IMAGES["辣子鸡"],
    "回锅肉": VERIFIED_IMAGES["辣子鸡"],

    # 汤品 - 使用酸汤鱼图片
    "酸汤": VERIFIED_IMAGES["酸汤鱼"],
    "豆花汤": VERIFIED_IMAGES["酸汤鱼"],
    "西红柿鸡蛋汤": VERIFIED_IMAGES["酸汤鱼"],
    "紫菜蛋花汤": VERIFIED_IMAGES["酸汤鱼"],

    # 主食 - 使用肠旺面和花溪牛肉粉图片
    "肠旺面": VERIFIED_IMAGES["肠旺面"],
    "花溪牛肉粉": VERIFIED_IMAGES["花溪牛肉粉"],
    "贵阳米粉": VERIFIED_IMAGES["肠旺面"],
    "豆花饭": VERIFIED_IMAGES["肠旺面"],
    "恋爱豆腐果": VERIFIED_IMAGES["花溪牛肉粉"],
    "黄粑": VERIFIED_IMAGES["花溪牛肉粉"],
    "豆沙窝": VERIFIED_IMAGES["花溪牛肉粉"],
    "贵州米粉": VERIFIED_IMAGES["肠旺面"],
    "豆花面": VERIFIED_IMAGES["肠旺面"],
    "糯米饭": VERIFIED_IMAGES["花溪牛肉粉"],
    "土豆饭": VERIFIED_IMAGES["花溪牛肉粉"],

    # 饮品 - 使用花溪牛肉粉图片（通用）
    "刺梨汁": VERIFIED_IMAGES["花溪牛肉粉"],
    "杨梅汤": VERIFIED_IMAGES["花溪牛肉粉"],
    "酸梅汤": VERIFIED_IMAGES["花溪牛肉粉"],
    "绿豆汤": VERIFIED_IMAGES["花溪牛肉粉"],
}

def update_all_images():
    """更新所有菜品图片"""
    db = SessionLocal()
    try:
        updated_count = 0
        for dish_name, image_url in DISH_IMAGE_MAP.items():
            menu = db.query(Menu).filter(Menu.name == dish_name).first()
            if menu:
                menu.image_url = image_url
                updated_count += 1
                print(f"[OK] {dish_name}")
            else:
                print(f"[SKIP] {dish_name} - not found")

        db.commit()
        print(f"\n[SUCCESS] Updated {updated_count} dish images")

    except Exception as e:
        print(f"[ERROR] {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    update_all_images()
