# Render 部署指南

## 🚀 部署步骤

### 第一步：准备 GitHub 仓库

1. **创建 GitHub 仓库**
   - 访问 https://github.com/new
   - 仓库名: `meal-ordering`
   - 设为 Public（免费用户必须公开仓库）

2. **上传代码到 GitHub**
   ```bash
   cd E:/meal-ordering
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin https://github.com/你的用户名/meal-ordering.git
   git push -u origin main
   ```

### 第二步：部署后端到 Render

1. **注册 Render 账号**
   - 访问 https://render.com/
   - 使用 GitHub 账号登录

2. **创建 Web Service**
   - 点击 "New" → "Web Service"
   - 选择你的 GitHub 仓库 `meal-ordering`

3. **配置服务**
   - **Name**: `meal-ordering-backend`
   - **Region**: 选择离你最近的区域
   - **Branch**: `main`
   - **Root Directory**: `meal-ordering-backend`
   - **Runtime**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`

4. **设置环境变量**
   - 点击 "Environment" 标签
   - 添加环境变量：
     - `CORS_ORIGINS`: `https://meal-ordering-frontend.vercel.app`
     - `PYTHON_VERSION`: `3.12.10`

5. **选择免费计划**
   - Instance Type: `Free`
   - 点击 "Create Web Service"

6. **等待部署完成**
   - 部署需要 5-10 分钟
   - 完成后会显示 URL，例如: `https://meal-ordering-backend.onrender.com`

### 第三步：更新前端环境变量

1. **获取后端 URL**
   - 在 Render 控制台复制你的服务 URL
   - 例如: `https://meal-ordering-backend.onrender.com`

2. **更新 Vercel 环境变量**
   - 访问 https://vercel.com/
   - 进入你的项目 `meal-ordering-frontend`
   - 点击 "Settings" → "Environment Variables"
   - 添加:
     - Name: `VITE_API_BASE_URL`
     - Value: `https://meal-ordering-backend.onrender.com`
   - 点击 "Save"

3. **重新部署前端**
   ```bash
   cd E:/meal-ordering/meal-ordering-frontend
   vercel env pull .env.production
   vercel --prod --yes
   ```

### 第四步：初始化数据库

1. **访问后端 API**
   - 浏览器打开: `https://meal-ordering-backend.onrender.com/docs`
   - 应该能看到 FastAPI 文档页面

2. **检查菜品数据**
   - 访问: `https://meal-ordering-backend.onrender.com/api/menus/`
   - 如果返回空数据，需要手动添加菜品

3. **添加菜品数据**
   - 在本地运行脚本，通过 API 添加数据
   - 或者直接在 Render 控制台的 Shell 中运行初始化脚本

### 第五步：测试访问

1. **访问前端**
   - 打开: https://meal-ordering-frontend.vercel.app
   - 测试菜单展示、购物车、订单等功能

2. **分享给他人**
   - 将链接 https://meal-ordering-frontend.vercel.app 分享给任何人
   - 他们可以直接访问使用

## ⚠️ 注意事项

### 免费计划限制
- **Render 免费计划**:
  - 服务会在 15 分钟无活动后休眠
  - 首次访问需要等待 30-60 秒唤醒
  - 每月 750 小时免费
  - 不能使用自定义域名

- **Vercel 免费计划**:
  - 每月 100GB 流量
  - 自动 HTTPS
  - 全球 CDN

### 数据库持久化
- SQLite 数据库文件保存在 Render 的临时存储中
- 服务重启后数据可能丢失
- 建议：
  - 升级到付费计划（$7/月）获得持久存储
  - 或迁移到 PostgreSQL 数据库

### 性能优化
- 免费计划性能有限
- 如果访问量大，建议升级到付费计划

## 🔧 故障排除

### 前端无法访问后端
1. 检查 `VITE_API_BASE_URL` 是否正确
2. 检查后端 CORS 配置
3. 查看 Render 日志

### 部署失败
1. 检查 `requirements.txt` 是否正确
2. 查看 Render 构建日志
3. 确保 Python 版本兼容

### 数据库问题
1. 检查数据库文件路径
2. 查看 Render 运行日志
3. 考虑迁移到 PostgreSQL

## 📞 获取帮助

- Render 文档: https://render.com/docs
- Vercel 文档: https://vercel.com/docs
- GitHub Issues: 提交问题到你的仓库

## 🎯 快速部署清单

- [ ] 创建 GitHub 仓库
- [ ] 上传代码到 GitHub
- [ ] 注册 Render 账号
- [ ] 创建 Web Service
- [ ] 配置环境变量
- [ ] 等待部署完成
- [ ] 更新前端环境变量
- [ ] 重新部署前端
- [ ] 测试访问
- [ ] 分享链接
