#!/bin/bash

echo "========================================"
echo "家庭点菜小程序安装脚本"
echo "========================================"
echo

echo "[1/6] 检查 Python 环境..."
if ! command -v python3 &> /dev/null; then
    echo "错误: 未找到 Python3，请先安装 Python 3.8+"
    exit 1
fi
echo "Python 环境正常"

echo "[2/6] 检查 Node.js 环境..."
if ! command -v node &> /dev/null; then
    echo "错误: 未找到 Node.js，请先安装 Node.js 16+"
    exit 1
fi
echo "Node.js 环境正常"

echo "[3/6] 安装后端依赖..."
cd meal-ordering-backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cd ..
echo "后端依赖安装完成"

echo "[4/6] 安装前端依赖..."
cd meal-ordering-frontend
npm install
cd ..
echo "前端依赖安装完成"

echo "[5/6] 初始化数据库..."
cd meal-ordering-backend
source venv/bin/activate
python3 -c "from app.database import engine, Base; from app.models import *; Base.metadata.create_all(bind=engine); print('数据库初始化完成')"
cd ..

echo "[6/6] 安装完成！"
echo
echo "========================================"
echo "安装完成！现在可以运行 ./start.sh 启动项目"
echo "========================================"
