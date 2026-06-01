# 部署指南 - Vercel + Railway

## 🚀 部署步骤

### 第一步：部署后端到 Railway

1. **注册 Railway 账号**
   - 访问 https://railway.app/
   - 使用 GitHub 账号登录

2. **创建新项目**
   - 点击 "New Project"
   - 选择 "Deploy from GitHub repo"
   - 选择你的项目仓库

3. **配置后端服务**
   - Root Directory: `meal-ordering-backend`
   - Start Command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`

4. **设置环境变量**
   - `CORS_ORIGINS`: `*`（部署前端后改为实际域名）

5. **获取后端URL**
   - 部署成功后，Railway 会提供一个 URL
   - 例如: `https://your-app.railway.app`

### 第二步：部署前端到 Vercel

1. **注册 Vercel 账号**
   - 访问 https://vercel.com/
   - 使用 GitHub 账号登录

2. **导入项目**
   - 点击 "New Project"
   - 选择你的 GitHub 仓库

3. **配置前端**
   - Framework Preset: Vite
   - Root Directory: `meal-ordering-frontend`
   - Build Command: `npm run build`
   - Output Directory: `dist`

4. **设置环境变量**
   - `VITE_API_BASE_URL`: 你的 Railway 后端 URL
   - 例如: `https://your-app.railway.app`

5. **部署**
   - 点击 "Deploy"
   - 等待部署完成

### 第三步：更新后端 CORS

1. **回到 Railway**
   - 更新环境变量 `CORS_ORIGINS`
   - 设置为你的 Vercel 前端 URL
   - 例如: `https://your-app.vercel.app`

2. **重新部署后端**
   - Railway 会自动重新部署

## 🔧 部署后配置

### 更新数据库

部署后需要初始化数据库数据：

```bash
# 连接到 Railway 的后端服务
# 运行初始化脚本
python update_images_chinese.py
```

### 测试访问

1. 访问你的 Vercel 前端 URL
2. 测试菜单展示、购物车、订单等功能
3. 确保 API 请求正常

## 📱 分享给他人

部署完成后，你可以将 Vercel 前端 URL 分享给任何人：

```
https://your-app.vercel.app
```

他们可以通过这个链接访问你的点菜小程序！

## ⚠️ 注意事项

1. **免费额度限制**
   - Vercel: 每月 100GB 流量
   - Railway: 每月 $5 免费额度

2. **数据库持久化**
   - Railway 的 SQLite 数据库是持久化的
   - 但建议定期备份

3. **自定义域名**
   - 可以在 Vercel 和 Railway 中配置自定义域名

4. **HTTPS**
   - Vercel 和 Railway 都自动提供 HTTPS

## 🎯 快速部署清单

- [ ] 注册 Railway 账号
- [ ] 部署后端到 Railway
- [ ] 获取后端 URL
- [ ] 注册 Vercel 账号
- [ ] 部署前端到 Vercel
- [ ] 设置前端环境变量
- [ ] 更新后端 CORS
- [ ] 测试访问
- [ ] 分享链接

## 💡 故障排除

### 前端无法访问后端
- 检查 `VITE_API_BASE_URL` 是否正确
- 检查后端 CORS 配置

### 数据库问题
- 检查 Railway 的数据库配置
- 查看 Railway 的日志

### 部署失败
- 检查 `package.json` 和 `requirements.txt`
- 查看部署日志

## 📞 获取帮助

- Vercel 文档: https://vercel.com/docs
- Railway 文档: https://docs.railway.app/
- GitHub Issues: 提交问题到你的仓库
