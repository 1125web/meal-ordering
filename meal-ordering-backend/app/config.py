import os

# 数据库配置
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./meal_ordering.db")

# 服务器配置
PORT = int(os.getenv("PORT", 8000))

# CORS配置
CORS_ORIGINS = os.getenv("CORS_ORIGINS", "*").split(",")
