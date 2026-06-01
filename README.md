# 家庭点菜小程序

一个基于 Vue 3 + Python FastAPI 的家庭点菜小程序，为家庭聚餐提供便捷的点菜体验。

## 功能特性

- 🍽️ **菜单展示**：分类展示菜品，支持搜索和筛选
- 🛒 **购物车**：添加/删除菜品，调整数量，添加备注
- 📋 **下单支付**：填写用餐信息，提交订单
- 📊 **订单管理**：查看历史订单，订单状态跟踪
- 📱 **响应式设计**：支持手机和电脑访问

## 技术栈

### 前端
- Vue 3
- Vue Router 4
- Pinia (状态管理)
- Element Plus (UI组件库)
- Axios (HTTP客户端)
- Vite (构建工具)

### 后端
- Python 3.12
- FastAPI (Web框架)
- SQLAlchemy (ORM)
- SQLite (数据库)
- Pydantic (数据验证)

## 项目结构

```
meal-ordering/
├── meal-ordering-frontend/     # 前端项目
│   ├── public/                 # 静态资源
│   ├── src/
│   │   ├── api/               # API接口
│   │   ├── assets/            # 资源文件
│   │   ├── components/        # 组件
│   │   ├── router/            # 路由配置
│   │   ├── stores/            # 状态管理
│   │   ├── views/             # 页面
│   │   ├── App.vue            # 根组件
│   │   └── main.js            # 入口文件
│   ├── index.html
│   ├── package.json
│   └── vite.config.js
│
├── meal-ordering-backend/      # 后端项目
│   ├── app/
│   │   ├── models/            # 数据模型
│   │   ├── schemas/           # 数据模式
│   │   ├── routers/           # 路由
│   │   ├── services/          # 业务逻辑
│   │   ├── utils/             # 工具函数
│   │   ├── database.py        # 数据库配置
│   │   └── main.py            # 主应用
│   ├── alembic/               # 数据库迁移
│   ├── requirements.txt
│   └── run.py
│
└── README.md
```

## 快速开始

### 1. 启动后端

```bash
# 进入后端目录
cd meal-ordering-backend

# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt

# 启动后端服务
python run.py
```

后端服务将在 http://localhost:8000 启动

### 2. 启动前端

```bash
# 进入前端目录
cd meal-ordering-frontend

# 安装依赖
npm install

# 启动开发服务器
npm run dev
```

前端服务将在 http://localhost:5173 启动

### 3. 访问应用

打开浏览器访问 http://localhost:5173

## API 文档

启动后端后，可以访问以下地址查看API文档：

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 主要功能说明

### 菜单展示
- 支持按分类筛选（凉菜、热菜、汤品、主食、饮品）
- 支持关键词搜索
- 显示菜品图片、价格、描述、口味标签
- 推荐菜品标识

### 购物车
- 添加菜品到购物车
- 调整菜品数量
- 为单个菜品添加备注（如少辣、不要香菜）
- 实时计算总价
- 数据保存在本地存储

### 订单管理
- 填写用餐信息（人数、时间、联系人）
- 提交订单
- 查看订单列表
- 查看订单详情
- 订单状态流转（待确认 → 已确认 → 准备中 → 已完成）
- 订单统计

## 数据库

使用 SQLite 数据库，数据文件保存在 `meal-ordering-backend/meal_ordering.db`

### 主要数据表
- `menus` - 菜单表
- `orders` - 订单表
- `order_items` - 订单详情表

## 开发说明

### 添加新菜品

可以通过 API 或直接在数据库中添加新菜品：

```python
# 通过 API 添加
POST /api/menus/
{
    "name": "菜品名称",
    "category": "热菜",
    "price": 38.0,
    "description": "菜品描述",
    "taste_tags": "麻辣,鲜香",
    "is_available": true,
    "is_recommended": false
}
```

### 自定义配置

#### 前端配置
修改 `vite.config.js` 中的代理配置：

```javascript
server: {
  proxy: {
    '/api': {
      target: 'http://localhost:8000',  // 后端地址
      changeOrigin: true
    }
  }
}
```

#### 后端配置
修改 `app/database.py` 中的数据库配置：

```python
SQLALCHEMY_DATABASE_URL = "sqlite:///./meal_ordering.db"
```

## 部署

### 前端部署

```bash
# 构建生产版本
npm run build

# 构建产物在 dist 目录
```

### 后端部署

```bash
# 使用 uvicorn 运行
uvicorn app.main:app --host 0.0.0.0 --port 8000

# 或使用 gunicorn
pip install gunicorn
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker
```

## 扩展功能

### 可以添加的功能
1. 用户系统（微信登录）
2. 支付集成（微信支付）
3. 菜品评价
4. 智能推荐
5. 营养分析
6. 管理后台
7. 数据统计

## 常见问题

### Q: 如何修改端口？
A: 
- 前端：修改 `vite.config.js` 中的 `server.port`
- 后端：修改 `run.py` 中的 `port` 参数

### Q: 如何添加新的菜品分类？
A: 直接在数据库中添加，或通过 API 创建菜品时指定新分类

### Q: 数据如何备份？
A: 复制 `meal_ordering.db` 文件即可

## 许可证

MIT License

## 联系方式

如有问题或建议，请提交 Issue 或 Pull Request
