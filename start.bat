@echo off
echo ========================================
echo 家庭点菜小程序启动脚本
echo ========================================
echo.

echo [1/4] 启动后端服务...
cd meal-ordering-backend
start "后端服务" cmd /k "venv\Scripts\activate && python run.py"
cd ..

echo [2/4] 等待后端启动...
timeout /t 3 /nobreak > nul

echo [3/4] 启动前端服务...
cd meal-ordering-frontend
start "前端服务" cmd /k "npm run dev"
cd ..

echo [4/4] 启动完成！
echo.
echo ========================================
echo 服务已启动：
echo - 后端: http://localhost:8000
echo - 前端: http://localhost:5173
echo - API文档: http://localhost:8000/docs
echo ========================================
echo.
echo 按任意键退出此窗口...
pause > nul
