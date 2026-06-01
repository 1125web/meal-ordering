@echo off
echo ========================================
echo 家庭点菜小程序安装脚本
echo ========================================
echo.

echo [1/6] 检查 Python 环境...
python --version > nul 2>&1
if errorlevel 1 (
    echo 错误: 未找到 Python，请先安装 Python 3.8+
    pause
    exit /b 1
)
echo Python 环境正常

echo [2/6] 检查 Node.js 环境...
node --version > nul 2>&1
if errorlevel 1 (
    echo 错误: 未找到 Node.js，请先安装 Node.js 16+
    pause
    exit /b 1
)
echo Node.js 环境正常

echo [3/6] 安装后端依赖...
cd meal-ordering-backend
python -m venv venv
call venv\Scripts\activate
pip install -r requirements.txt
cd ..
echo 后端依赖安装完成

echo [4/6] 安装前端依赖...
cd meal-ordering-frontend
call npm install
cd ..
echo 前端依赖安装完成

echo [5/6] 初始化数据库...
cd meal-ordering-backend
call venv\Scripts\activate
python -c "from app.database import engine, Base; from app.models import *; Base.metadata.create_all(bind=engine); print('数据库初始化完成')"
cd ..

echo [6/6] 安装完成！
echo.
echo ========================================
echo 安装完成！现在可以运行 start.bat 启动项目
echo ========================================
echo.
pause
