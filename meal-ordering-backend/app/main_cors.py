import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from .database import engine, Base
from .routers import menu_router, order_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="家庭点菜小程序 API", version="1.0.0")

CORS_ORIGINS = os.getenv("CORS_ORIGINS", "*").split(",")

app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

if not os.path.exists("uploads"):
    os.makedirs("uploads")
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

app.include_router(menu_router)
app.include_router(order_router)

@app.get("/")
async def root():
    return {"message": "家庭点菜小程序 API", "version": "1.0.0"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

@app.on_event("startup")
async def init_data():
    from .database import SessionLocal
    from .models.menu import Menu
    db = SessionLocal()
    try:
        if db.query(Menu).count() == 0:
            dishes = [
                Menu(name="折耳根", category="凉菜", price=4.0, description="贵州特色凉菜", taste_tags="清淡,爽口,特色", is_available=True, is_recommended=True),
                Menu(name="酸汤鱼", category="热菜", price=15.0, description="贵州招牌菜", taste_tags="酸辣,鲜香,招牌", is_available=True, is_recommended=True),
                Menu(name="辣子鸡", category="热菜", price=12.0, description="贵阳经典菜", taste_tags="麻辣,香脆,经典", is_available=True, is_recommended=True),
            ]
            db.add_all(dishes)
            db.commit()
    finally:
        db.close()
