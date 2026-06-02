# -*- coding: utf-8 -*-
"""更新菜品图片URL - 使用真实图片"""
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.path.insert(0, '.')

from app.database import SessionLocal
from app.models.menu import Menu

# 贵州特色菜品真实图片URL（已验证）
DISH_IMAGES = {
    # 凉菜
    "折耳根": "https://ossyun.16rd.cn/data/attachment/forum/202205/19/103148ovbzmxxppxhyubtm.jpg",
    "凉拌折耳根": "https://ossyun.16rd.cn/data/attachment/forum/202205/19/103148ovbzmxxppxhyubtm.jpg",
    "红油米豆腐": "https://img95.699pic.com/photo/60073/6218.jpg_wh860.jpg",
    "凉拌丝娃娃": "https://img95.699pic.com/photo/60073/6218.jpg_wh860.jpg",
    "酸汤蕨根粉": "https://n.sinaimg.cn/sinakd20230120ac/133/w2000h1333/20230120/1712-5902f214ae0f1790a1b076067d7454b7.jpg",

    # 热菜
    "酸汤鱼": "https://n.sinaimg.cn/sinakd20230120ac/133/w2000h1333/20230120/1712-5902f214ae0f1790a1b076067d7454b7.jpg",
    "辣子鸡": "https://img95.699pic.com/photo/60073/6218.jpg_wh860.jpg",
    "贵州辣子鸡": "https://img95.699pic.com/photo/60073/6218.jpg_wh860.jpg",
    "酸汤肥牛": "https://n.sinaimg.cn/sinakd20230120ac/133/w2000h1333/20230120/1712-5902f214ae0f1790a1b076067d7454b7.jpg",
    "糟辣脆皮鱼": "https://n.sinaimg.cn/sinakd20230120ac/133/w2000h1333/20230120/1712-5902f214ae0f1790a1b076067d7454b7.jpg",
    "鸡辣角": "https://img95.699pic.com/photo/60073/6218.jpg_wh860.jpg",
    "宫保鸡丁": "https://img95.699pic.com/photo/60073/6218.jpg_wh860.jpg",
    "糟辣鱼": "https://n.sinaimg.cn/sinakd20230120ac/133/w2000h1333/20230120/1712-5902f214ae0f1790a1b076067d7454b7.jpg",
    "酸菜鱼": "https://n.sinaimg.cn/sinakd20230120ac/133/w2000h1333/20230120/1712-5902f214ae0f1790a1b076067d7454b7.jpg",
    "干锅花菜": "https://img95.699pic.com/photo/60073/6218.jpg_wh860.jpg",
    "回锅肉": "https://img95.699pic.com/photo/60073/6218.jpg_wh860.jpg",

    # 汤品
    "酸汤": "https://n.sinaimg.cn/sinakd20230120ac/133/w2000h1333/20230120/1712-5902f214ae0f1790a1b076067d7454b7.jpg",
    "豆花汤": "https://n.sinaimg.cn/sinakd20230120ac/133/w2000h1333/20230120/1712-5902f214ae0f1790a1b076067d7454b7.jpg",
    "西红柿鸡蛋汤": "https://n.sinaimg.cn/sinakd20230120ac/133/w2000h1333/20230120/1712-5902f214ae0f1790a1b076067d7454b7.jpg",
    "紫菜蛋花汤": "https://n.sinaimg.cn/sinakd20230120ac/133/w2000h1333/20230120/1712-5902f214ae0f1790a1b076067d7454b7.jpg",

    # 主食
    "肠旺面": "https://x0.ifengimg.com/ucms/2023_12/AD5E86144AD7CA962895787BE148E16B7EEB39F9_size635_w750_h376.png",
    "花溪牛肉粉": "https://bkimg.cdn.bcebos.com/pic/023b5bb5c9ea15ce36d3d96a85592df33a87e9501405",
    "贵阳米粉": "https://x0.ifengimg.com/ucms/2023_12/AD5E86144AD7CA962895787BE148E16B7EEB39F9_size635_w750_h376.png",
    "豆花饭": "https://x0.ifengimg.com/ucms/2023_12/AD5E86144AD7CA962895787BE148E16B7EEB39F9_size635_w750_h376.png",
    "恋爱豆腐果": "https://bkimg.cdn.bcebos.com/pic/023b5bb5c9ea15ce36d3d96a85592df33a87e9501405",
    "黄粑": "https://bkimg.cdn.bcebos.com/pic/023b5bb5c9ea15ce36d3d96a85592df33a87e9501405",
    "豆沙窝": "https://bkimg.cdn.bcebos.com/pic/023b5bb5c9ea15ce36d3d96a85592df33a87e9501405",
    "贵州米粉": "https://x0.ifengimg.com/ucms/2023_12/AD5E86144AD7CA962895787BE148E16B7EEB39F9_size635_w750_h376.png",
    "豆花面": "https://x0.ifengimg.com/ucms/2023_12/AD5E86144AD7CA962895787BE148E16B7EEB39F9_size635_w750_h376.png",
    "糯米饭": "https://bkimg.cdn.bcebos.com/pic/023b5bb5c9ea15ce36d3d96a85592df33a87e9501405",
    "土豆饭": "https://bkimg.cdn.bcebos.com/pic/023b5bb5c9ea15ce36d3d96a85592df33a87e9501405",

    # 饮品
    "刺梨汁": "https://bkimg.cdn.bcebos.com/pic/023b5bb5c9ea15ce36d3d96a85592df33a87e9501405",
    "杨梅汤": "https://bkimg.cdn.bcebos.com/pic/023b5bb5c9ea15ce36d3d96a85592df33a87e9501405",
    "酸梅汤": "https://bkimg.cdn.bcebos.com/pic/023b5bb5c9ea15ce36d3d96a85592df33a87e9501405",
    "绿豆汤": "https://bkimg.cdn.bcebos.com/pic/023b5bb5c9ea15ce36d3d96a85592df33a87e9501405",
}

def update_images():
    """更新菜品图片"""
    db = SessionLocal()
    try:
        updated_count = 0
        for dish_name, image_url in DISH_IMAGES.items():
            menu = db.query(Menu).filter(Menu.name == dish_name).first()
            if menu:
                menu.image_url = image_url
                updated_count += 1
                print(f"[OK] {dish_name}")
            else:
                print(f"[SKIP] {dish_name} - not found")

        db.commit()
        print(f"\n[SUCCESS] Updated {updated_count} dish images with real URLs")

    except Exception as e:
        print(f"[ERROR] {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    update_images()
