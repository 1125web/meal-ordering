# GitHub 上传指南

## 📋 代码已准备完成

✅ Git 仓库已初始化
✅ 代码已提交（101个文件）
✅ 分支已设置为 main

## 🚀 上传到 GitHub

### 步骤1：创建 GitHub 仓库

1. 访问 https://github.com/new
2. 填写信息：
   - **Repository name**: `meal-ordering`
   - **Description**: 家庭点菜小程序
   - **Visibility**: Public（免费用户必须公开）
3. 点击 "Create repository"

### 步骤2：上传代码

在终端中运行以下命令（替换 `你的用户名` 为你的 GitHub 用户名）：

```bash
cd E:/meal-ordering
git remote add origin https://github.com/你的用户名/meal-ordering.git
git push -u origin main
```

### 步骤3：验证上传

1. 访问你的 GitHub 仓库页面
2. 确认所有文件都已上传
3. 检查 README.md 是否正确显示

## 📁 上传的文件结构

```
meal-ordering/
├── meal-ordering-frontend/     # 前端代码
├── meal-ordering-backend/      # 后端代码
├── .gitignore                  # Git 忽略文件
├── README.md                   # 项目说明
├── DEPLOY.md                   # 部署指南
├── RENDER_DEPLOY.md            # Render 部署指南
├── install.bat                 # Windows 安装脚本
├── install.sh                  # Linux/Mac 安装脚本
├── start.bat                   # Windows 启动脚本
└── start.sh                    # Linux/Mac 启动脚本
```

## ⚠️ 注意事项

1. **图片文件**：菜品图片已包含在仓库中
2. **环境变量**：`.env` 文件已被 `.gitignore` 忽略
3. **数据库文件**：`.db` 文件已被忽略
4. **依赖目录**：`node_modules/` 和 `venv/` 已被忽略

## 🎯 上传完成后

上传完成后，你可以：
1. 按照 `RENDER_DEPLOY.md` 部署后端到 Render
2. 前端已经部署到 Vercel
3. 更新前端环境变量指向后端 URL
4. 分享链接给他人使用

## 💡 如果遇到问题

### 认证问题
如果提示需要认证：
1. 访问 https://github.com/settings/tokens
2. 创建 Personal Access Token
3. 使用 token 作为密码

### 推送被拒绝
如果提示推送被拒绝：
```bash
git pull origin main --rebase
git push -u origin main
```

## 📞 获取帮助

- GitHub 文档: https://docs.github.com
- Git 教程: https://git-scm.com/docs/gittutorial
