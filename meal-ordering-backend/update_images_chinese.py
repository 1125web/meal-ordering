# -*- coding: utf-8 -*-
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.path.insert(0, '.')

from app.database import SessionLocal
from app.models.menu import Menu

DISH_IMAGES = {
    # 凉菜
    "折耳根": "/images/dishes/凉拌折耳根.png",
    "凉拌折耳根": "/images/dishes/凉拌折耳根.png",
    "红油米豆腐": "/images/dishes/凉拌丝娃娃.png",
    "凉拌丝娃娃": "/images/dishes/凉拌丝娃娃.png",
    "酸汤蕨根粉": "/images/dishes/酸汤蕨根粉.png",

    # 热菜
    "酸汤鱼": "/images/dishes/酸汤鱼.png",
    "辣子鸡": "/images/dishes/辣子鸡.png",
    "贵州辣子鸡": "/images/dishes/贵州辣子鸡.png",
    "酸汤肥牛": "/images/dishes/酸汤肥牛.png",
    "糟辣脆皮鱼": "/images/dishes/糟辣脆皮鱼.png",
    "鸡辣角": "/images/dishes/鸡辣角.png",
    "宫保鸡丁": "/images/dishes/宫保鸡丁.png",
    "糟辣鱼": "/images/dishes/糟辣鱼.png",
    "酸菜鱼": "/images/dishes/酸菜鱼.png",
    "干锅花菜": "/images/dishes/干锅花菜.png",
    "回锅肉": "/images/dishes/回锅肉.png",

    # 汤品
    "酸汤": "/images/dishes/贵州红酸汤.png",
    "豆花汤": "/images/dishes/豆花汤.png",
    "西红柿鸡蛋汤": "/images/dishes/西红柿鸡蛋汤.png",
    "紫菜蛋花汤": "/images/dishes/紫菜蛋花汤.png",

    # 主食
    "肠旺面": "/images/dishes/肠旺面.png",
    "花溪牛肉粉": "/images/dishes/花溪牛肉粉.png",
    "贵阳米粉": "/images/dishes/贵阳米粉.png",
    "豆花饭": "/images/dishes/豆花饭.png",
    "恋爱豆腐果": "/images/dishes/豆沙窝.png",
    "黄粑": "/images/dishes/贵阳糯米饭.png",
    "豆沙窝": "/images/dishes/豆沙窝.png",
    "贵州米粉": "/images/dishes/贵阳米粉.png",
    "豆花面": "/images/dishes/豆花面.png",
    "糯米饭": "/images/dishes/贵阳糯米饭.png",
    "土豆饭": "/images/dishes/洋芋土豆饭.png",

    # 饮品
    "刺梨汁": "/images/dishes/贵州红酸汤.png",
    "杨梅汤": "/images/dishes/豆花汤.png",
    "酸梅汤": "/images/dishes/贵州红酸汤.png",
    "绿豆汤": "/images/dishes/豆花汤.png",
}

db = SessionLocal()
try:
    count = 0
    for name, url in DISH_IMAGES.items():
        menu = db.query(Menu).filter(Menu.name == name).first()
        if menu:
            menu.image_url = url
            count += 1
            print(f"[OK] {name} -> {url.split('/')[-1]}")
        else:
            print(f"[SKIP] {name}")
    db.commit()
    print(f"\n[SUCCESS] Updated {count} dishes")
except Exception as e:
    print(f"[ERROR] {e}")
    db.rollback()
finally:
    db.close()
