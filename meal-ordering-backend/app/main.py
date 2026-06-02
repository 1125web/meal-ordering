from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import os

from .database import engine, Base
from .routers import menu_router, order_router

# 创建数据库表
Base.metadata.create_all(bind=engine)

# 创建FastAPI应用
app = FastAPI(
    title="家庭点菜小程序 API",
    description="为家庭聚餐提供便捷的点菜体验",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# 配置CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 生产环境应该限制具体域名
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 挂载静态文件（图片）
if not os.path.exists("uploads"):
    os.makedirs("uploads")
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

# 注册路由
app.include_router(menu_router)
app.include_router(order_router)

@app.get("/")
async def root():
    """根路径"""
    return {
        "message": "欢迎使用家庭点菜小程序 API",
        "version": "1.0.0",
        "docs": "/docs"
    }

@app.get("/health")
async def health_check():
    """健康检查"""
    return {"status": "healthy"}

# 初始化示例数据
@app.on_event("startup")
async def init_data():
    """初始化示例数据"""
    from .database import SessionLocal
    from .models.menu import Menu
    from .services.menu_service import MenuService

    db = SessionLocal()
    try:
        # 检查是否已有数据
        if db.query(Menu).count() == 0:
            # 创建示例菜品
            sample_menus = [
                Menu(
                    name="凉拌黄瓜",
                    category="凉菜",
                    price=18.0,
                    description="清爽开胃，夏日必备",
                    taste_tags="清淡,爽口",
                    is_available=True,
                    is_recommended=True
                ),
                Menu(
                    name="皮蛋豆腐",
                    category="凉菜",
                    price=22.0,
                    description="经典凉菜，口感细腻",
                    taste_tags="清淡,嫩滑",
                    is_available=True,
                    is_recommended=False
                ),
                Menu(
                    name="红烧肉",
                    category="热菜",
                    price=48.0,
                    description="肥而不腻，入口即化",
                    taste_tags="咸香,浓郁",
                    is_available=True,
                    is_recommended=True
                ),
                Menu(
                    name="宫保鸡丁",
                    category="热菜",
                    price=38.0,
                    description="经典川菜，麻辣鲜香",
                    taste_tags="麻辣,鲜香",
                    is_available=True,
                    is_recommended=True
                ),
                Menu(
                    name="清蒸鲈鱼",
                    category="热菜",
                    price=68.0,
                    description="新鲜鲈鱼，清淡鲜美",
                    taste_tags="清淡,鲜美",
                    is_available=True,
                    is_recommended=True
                ),
                Menu(
                    name="番茄炒蛋",
                    category="热菜",
                    price=28.0,
                    description="家常菜，营养美味",
                    taste_tags="酸甜,家常",
                    is_available=True,
                    is_recommended=False
                ),
                Menu(
                    name="紫菜蛋花汤",
                    category="汤品",
                    price=15.0,
                    description="清淡可口，营养丰富",
                    taste_tags="清淡,营养",
                    is_available=True,
                    is_recommended=False
                ),
                Menu(
                    name="酸辣汤",
                    category="汤品",
                    price=20.0,
                    description="开胃暖身，酸辣可口",
                    taste_tags="酸辣,开胃",
                    is_available=True,
                    is_recommended=True
                ),
                Menu(
                    name="米饭",
                    category="主食",
                    price=3.0,
                    description="香软可口",
                    taste_tags="主食",
                    is_available=True,
                    is_recommended=False
                ),
                Menu(
                    name="炒面",
                    category="主食",
                    price=15.0,
                    description="配料丰富，口感劲道",
                    taste_tags="咸香,劲道",
                    is_available=True,
                    is_recommended=False
                ),
                Menu(
                    name="可乐",
                    category="饮品",
                    price=5.0,
                    description="冰镇可乐",
                    is_available=True,
                    is_recommended=False
                ),
                Menu(
                    name="橙汁",
                    category="饮品",
                    price=8.0,
                    description="新鲜橙汁",
                    is_available=True,
                    is_recommended=False
                ),
            ]

            db.add_all(sample_menus)
            db.commit()
            print("示例数据初始化完成")
    finally:
        db.close()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
