#!/bin/bash

echo "========================================"
echo "家庭点菜小程序启动脚本"
echo "========================================"
echo

echo "[1/4] 启动后端服务..."
cd meal-ordering-backend
source venv/bin/activate
python run.py &
BACKEND_PID=$!
cd ..

echo "[2/4] 等待后端启动..."
sleep 3

echo "[3/4] 启动前端服务..."
cd meal-ordering-frontend
npm run dev &
FRONTEND_PID=$!
cd ..

echo "[4/4] 启动完成！"
echo
echo "========================================"
echo "服务已启动："
echo "- 后端: http://localhost:8000"
echo "- 前端: http://localhost:5173"
echo "- API文档: http://localhost:8000/docs"
echo "========================================"
echo
echo "按 Ctrl+C 停止所有服务"

# 捕获退出信号
trap "kill $BACKEND_PID $FRONTEND_PID 2>/dev/null; exit" INT TERM

# 等待子进程
wait
