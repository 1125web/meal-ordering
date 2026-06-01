# 手动上传代码到 GitHub

## 🔴 网络问题

当前环境无法直接连接到 GitHub（HTTPS 连接被重置）。

## ✅ 解决方案

### 方案1：使用 GitHub Desktop（推荐）

1. **下载 GitHub Desktop**
   - 访问 https://desktop.github.com/
   - 下载并安装

2. **登录 GitHub**
   - 打开 GitHub Desktop
   - 使用你的 GitHub 账号登录

3. **添加本地仓库**
   - 点击 "File" → "Add local repository"
   - 选择 `E:\meal-ordering` 目录

4. **发布到 GitHub**
   - 点击 "Publish repository"
   - 填写：
     - **Name**: `meal-ordering`
     - **Description**: 家庭点菜小程序
     - **Keep this code private**: 取消勾选（公开仓库）
   - 点击 "Publish Repository"

### 方案2：使用 VS Code

1. **打开 VS Code**
   - 打开 `E:\meal-ordering` 文件夹

2. **初始化 Git**
   - 点击左侧 Git 图标
   - 点击 "Initialize Repository"

3. **提交代码**
   - 点击 "+" 暂存所有更改
   - 输入提交信息："Initial commit"
   - 点击 "Commit"

4. **推送到 GitHub**
   - 点击 "..." → "Remote" → "Add Remote"
   - 输入：`https://github.com/1125web/meal-ordering.git`
   - 点击 "Publish to GitHub"

### 方案3：使用代理

如果你有代理，可以配置 Git 使用代理：

```bash
# 设置代理
git config --global http.proxy http://127.0.0.1:7890
git config --global https.proxy http://127.0.0.1:7890

# 然后推送
cd E:\meal-ordering
git push -u origin main
```

### 方案4：手动上传

1. **下载代码**
   - 将 `E:\meal-ordering` 目录打包成 zip

2. **上传到 GitHub**
   - 访问 https://github.com/1125web/meal-ordering
   - 点击 "Add file" → "Upload files"
   - 拖拽 zip 文件上传
   - 点击 "Commit changes"

## 📋 上传完成后

上传完成后，请告诉我，我会继续帮你：
1. 部署后端到 Render
2. 更新前端环境变量
3. 测试访问

## 💡 如果还是不行

如果以上方案都不行，可以：
1. 使用手机热点
2. 使用 VPN
3. 在其他网络环境下上传
