# 📱 手机访问指南

## 前提条件

1. **手机和电脑必须连接到同一个 WiFi 网络**
2. **电脑的局域网 IP 地址**：`192.168.43.78`

## 配置步骤

### 1. 修改前端配置（已完成）

文件：`meal-ordering-frontend/vite.config.js`

```javascript
export default defineConfig({
  plugins: [vue()],
  server: {
    host: '0.0.0.0',  // 允许外部访问
    port: 5173,
    proxy: {
      '/api': {
        target: 'http://localhost:8000',
        changeOrigin: true
      }
    }
  }
})
```

### 2. 修改后端配置

文件：`meal-ordering-backend/run.py`

```python
import uvicorn

if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",  # 允许外部访问
        port=8000,
        reload=True,
        log_level="info"
    )
```

### 3. 配置 Windows 防火墙

#### 方法一：使用 PowerShell（推荐）

以管理员身份运行 PowerShell，执行以下命令：

```powershell
# 允许前端端口 5173
New-NetFirewallRule -DisplayName "Vite Dev Server" -Direction Inbound -Port 5173 -Protocol TCP -Action Allow

# 允许后端端口 8000
New-NetFirewallRule -DisplayName "FastAPI Server" -Direction Inbound -Port 8000 -Protocol TCP -Action Allow
```

#### 方法二：使用图形界面

1. 打开 **Windows Defender 防火墙**
2. 点击 **高级设置**
3. 选择 **入站规则** → **新建规则**
4. 选择 **端口** → **下一步**
5. 输入 `5173,8000` → **下一步**
6. 选择 **允许连接** → **完成**

## 重启服务

配置完成后，需要重启前端和后端服务：

### 停止当前服务

在运行服务的终端窗口中按 `Ctrl + C`

### 重启后端

```bash
cd E:\meal-ordering\meal-ordering-backend
venv\Scripts\activate
python run.py
```

### 重启前端

```bash
cd E:\meal-ordering\meal-ordering-frontend
npm run dev
```

## 手机访问

### 1. 确认手机和电脑在同一网络

- 手机连接 WiFi
- 电脑也连接同一个 WiFi

### 2. 在手机浏览器中访问

打开手机浏览器（Safari、Chrome 等），输入：

```
http://192.168.43.78:5173
```

### 3. 添加到主屏幕（可选）

#### iPhone (Safari)
1. 打开页面后，点击底部 **分享** 按钮
2. 选择 **添加到主屏幕**
3. 输入名称（如"家庭点菜"）
4. 点击 **添加**

#### Android (Chrome)
1. 打开页面后，点击右上角 **菜单** (⋮)
2. 选择 **添加到主屏幕**
3. 输入名称
4. 点击 **添加**

## 访问地址汇总

| 服务 | 电脑访问 | 手机访问 |
|------|----------|----------|
| 前端 | http://localhost:5173 | http://192.168.43.78:5173 |
| 后端 | http://localhost:8000 | http://192.168.43.78:8000 |
| API文档 | http://localhost:8000/docs | http://192.168.43.78:8000/docs |

## 常见问题

### Q: 手机无法访问？

**检查清单：**
- [ ] 手机和电脑在同一 WiFi？
- [ ] 防火墙已配置？
- [ ] 服务已重启？
- [ ] IP 地址正确？

### Q: 页面加载但 API 请求失败？

检查后端服务是否正常运行：
- 电脑浏览器访问 http://localhost:8000/docs
- 手机浏览器访问 http://192.168.43.78:8000/docs

### Q: 如何查看电脑 IP 地址？

```bash
ipconfig | findstr IPv4
```

### Q: 如何测试网络连通性？

在手机上 ping 电脑：
```
ping 192.168.43.78
```

## 二维码访问（可选）

生成二维码方便手机扫描访问：

1. 访问 https://cli.im/
2. 输入网址：`http://192.168.43.78:5173`
3. 生成二维码
4. 手机扫描即可访问

## 局域网内其他设备访问

配置完成后，同一 WiFi 下的所有设备都可以访问：

- 其他手机
- 平板电脑
- 其他电脑

只需在浏览器中输入 `http://192.168.43.78:5173`
