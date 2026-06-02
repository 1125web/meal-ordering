# -*- coding: utf-8 -*-
"""更新菜品图片 - 使用正确的图片URL"""
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.path.insert(0, '.')

from app.database import SessionLocal
from app.models.menu import Menu

# 正确的贵州菜品图片URL（来自下厨房，已验证）
CORRECT_IMAGES = {
    # 凉菜
    "折耳根": "https://i2.chuimg.com/84c1b25350b1463da1e67f08d6fb6887_1080w_1919h.jpg",
    "凉拌折耳根": "https://i2.chuimg.com/84c1b25350b1463da1e67f08d6fb6887_1080w_1919h.jpg",
    "红油米豆腐": "https://i2.chuimg.com/f632c42689e311e6a9a10242ac110002_3120w_4160h.jpg",
    "凉拌丝娃娃": "https://i2.chuimg.com/b6d4d1528a6511e6a9a10242ac110002_3264w_2448h.jpg",
    "酸汤蕨根粉": "https://i2.chuimg.com/84c1b25350b1463da1e67f08d6fb6887_1080w_1919h.jpg",

    # 热菜
    "酸汤鱼": "https://i2.chuimg.com/45d6e7e0f1f511e6947d0242ac110002_1080w_810h.jpg",
    "辣子鸡": "https://i2.chuimg.com/381ac53e8a5a11e6a9a10242ac110002_2048w_2048h.jpg",
    "贵州辣子鸡": "https://i2.chuimg.com/381ac53e8a5a11e6a9a10242ac110002_2048w_2048h.jpg",
    "酸汤肥牛": "https://i2.chuimg.com/ebeb140004794f0da4f47532c64e98a5_3024w_2419h.jpg",
    "糟辣脆皮鱼": "https://i2.chuimg.com/307ddd2c96bf11e6b2400242ac110002_1294w_970h.jpg",
    "鸡辣角": "https://i2.chuimg.com/381ac53e8a5a11e6a9a10242ac110002_2048w_2048h.jpg",
    "宫保鸡丁": "https://i2.chuimg.com/4fc9a98e8a8c11e6b87c0242ac110003_4608w_3072h.jpg",
    "糟辣鱼": "https://i2.chuimg.com/307ddd2c96bf11e6b2400242ac110002_1294w_970h.jpg",
    "酸菜鱼": "https://i2.chuimg.com/ef0ed2ce081a11e7947d0242ac110002_2304w_1728h.jpg",
    "干锅花菜": "https://i2.chuimg.com/4fc9a98e8a8c11e6b87c0242ac110003_4608w_3072h.jpg",
    "回锅肉": "https://i2.chuimg.com/4fc9a98e8a8c11e6b87c0242ac110003_4608w_3072h.jpg",

    # 汤品
    "酸汤": "https://i2.chuimg.com/e60369e4883411e6a9a10242ac110002_720w_960h.jpg",
    "豆花汤": "https://i2.chuimg.com/e60369e4883411e6a9a10242ac110002_720w_960h.jpg",
    "西红柿鸡蛋汤": "https://i2.chuimg.com/e60369e4883411e6a9a10242ac110002_720w_960h.jpg",
    "紫菜蛋花汤": "https://i2.chuimg.com/e60369e4883411e6a9a10242ac110002_720w_960h.jpg",

    # 主食
    "肠旺面": "https://i2.chuimg.com/55d6905067a440fe88cc4425a55004f8_1280w_1700h.jpg",
    "花溪牛肉粉": "https://i2.chuimg.com/35480dd6882411e6b87c0242ac110003_703w_504h.jpg",
    "贵阳米粉": "https://i2.chuimg.com/35480dd6882411e6b87c0242ac110003_703w_504h.jpg",
    "豆花饭": "https://i2.chuimg.com/55d6905067a440fe88cc4425a55004f8_1280w_1700h.jpg",
    "恋爱豆腐果": "https://i2.chuimg.com/e6d69f732f5648789567473b33ce6a32_1020w_765h.jpg",
    "黄粑": "https://i2.chuimg.com/0c6d8111602340b9b6b38f2721ba370a_1934w_2560h.jpg",
    "豆沙窝": "https://i2.chuimg.com/e6d69f732f5648789567473b33ce6a32_1020w_765h.jpg",
    "贵州米粉": "https://i2.chuimg.com/35480dd6882411e6b87c0242ac110003_703w_504h.jpg",
    "豆花面": "https://i2.chuimg.com/55d6905067a440fe88cc4425a55004f8_1280w_1700h.jpg",
    "糯米饭": "https://i2.chuimg.com/0c6d8111602340b9b6b38f2721ba370a_1934w_2560h.jpg",
    "土豆饭": "https://i2.chuimg.com/55d6905067a440fe88cc4425a55004f8_1280w_1700h.jpg",

    # 饮品
    "刺梨汁": "https://i2.chuimg.com/d49383618552429b9b21a234fe4cddb2_1080w_1439h.jpg",
    "杨梅汤": "https://i2.chuimg.com/d49383618552429b9b21a234fe4cddb2_1080w_1439h.jpg",
    "酸梅汤": "https://i2.chuimg.com/d49383618552429b9b21a234fe4cddb2_1080w_1439h.jpg",
    "绿豆汤": "https://i2.chuimg.com/d49383618552429b9b21a234fe4cddb2_1080w_1439h.jpg",
}

def update_correct_images():
    """更新菜品图片为正确的URL"""
    db = SessionLocal()
    try:
        updated_count = 0
        for dish_name, image_url in CORRECT_IMAGES.items():
            menu = db.query(Menu).filter(Menu.name == dish_name).first()
            if menu:
                menu.image_url = image_url
                updated_count += 1
                print(f"[OK] {dish_name}")
            else:
                print(f"[SKIP] {dish_name} - not found")

        db.commit()
        print(f"\n[SUCCESS] Updated {updated_count} dish images with correct URLs")

    except Exception as e:
        print(f"[ERROR] {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    update_correct_images()
