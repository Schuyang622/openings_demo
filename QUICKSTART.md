# Openings Platform - 快速启动指南

## 🚀 一键启动（开发环境）

### Windows 用户

创建 `start-all.bat`:

```batch
@echo off
echo ================================
echo Openings Platform 启动脚本
echo ================================
echo.

REM 启动后端
echo [1/3] 启动后端服务...
start cmd /k "cd backend && venv\Scripts\activate && python main.py"
timeout /t 3 /nobreak >nul

REM 启动PC前端
echo [2/3] 启动PC前端...
start cmd /k "cd pc_frontend && npm run dev"
timeout /t 2 /nobreak >nul

REM 启动移动端（可选）
echo [3/3] 启动移动端...
start cmd /k "cd app_frontend && npm run dev:h5"

echo.
echo ================================
echo 所有服务已启动！
echo ================================
echo 后端API: http://localhost:8000
echo PC前端: http://localhost:5173
echo 移动端: http://localhost:8080
echo API文档: http://localhost:8000/docs
echo ================================
pause
```

### macOS/Linux 用户

创建 `start-all.sh`:

```bash
#!/bin/bash

echo "================================"
echo "Openings Platform 启动脚本"
echo "================================"
echo ""

# 启动后端
echo "[1/3] 启动后端服务..."
cd backend
source venv/bin/activate
python main.py &
BACKEND_PID=$!
cd ..
sleep 3

# 启动PC前端
echo "[2/3] 启动PC前端..."
cd pc_frontend
npm run dev &
PC_FRONTEND_PID=$!
cd ..
sleep 2

# 启动移动端（可选）
echo "[3/3] 启动移动端..."
cd app_frontend
npm run dev:h5 &
APP_FRONTEND_PID=$!
cd ..

echo ""
echo "================================"
echo "所有服务已启动！"
echo "================================"
echo "后端API: http://localhost:8000"
echo "PC前端: http://localhost:5173"
echo "移动端: http://localhost:8080"
echo "API文档: http://localhost:8000/docs"
echo "================================"
echo ""
echo "按 Ctrl+C 停止所有服务"

# 捕获退出信号
trap "kill $BACKEND_PID $PC_FRONTEND_PID $APP_FRONTEND_PID" EXIT

# 等待
wait
```

使脚本可执行:
```bash
chmod +x start-all.sh
./start-all.sh
```

## 📋 分步启动

### 第一次运行前的准备

#### 1. 安装依赖

**后端**:
```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate

pip install -r requirements.txt
```

**PC前端**:
```bash
cd pc_frontend
npm install
```

**移动端**:
```bash
cd app_frontend
npm install
```

#### 2. 配置数据库

```bash
# 登录 MySQL
mysql -u root -p

# 创建数据库
CREATE DATABASE openings CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

# 导入数据
USE openings;
SOURCE backend/database/init.sql;
```

#### 3. 配置环境变量

```bash
cd backend
cp .env.example .env
# 编辑 .env 设置数据库连接信息
```

#### 4. 初始化管理员

```bash
cd backend
python init_admin.py
```

### 启动服务

#### 终端 1: 后端

```bash
cd backend

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate

python main.py
```

访问: http://localhost:8000

#### 终端 2: PC前端

```bash
cd pc_frontend
npm run dev
```

访问: http://localhost:5173

#### 终端 3: 移动端（可选）

```bash
cd app_frontend
npm run dev:h5
```

访问: http://localhost:8080

## 🧪 验证安装

### 1. 测试后端

访问 API 文档:
```
http://localhost:8000/docs
```

测试登录接口:
```bash
curl -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"admin123"}'
```

### 2. 测试前端

1. 打开 PC 前端: http://localhost:5173
2. 点击 "Post" 按钮
3. 应该跳转到登录页
4. 使用 admin/admin123 登录
5. 填写表单提交机会

### 3. 测试移动端

1. 打开移动端: http://localhost:8080
2. 点击搜索栏测试搜索
3. 切换筛选标签
4. 点击卡片查看详情
5. 点击 Post 按钮测试登录

## 🔧 常见启动问题

### 问题 1: 后端启动失败

**错误**: `ModuleNotFoundError`

**解决**:
```bash
cd backend
pip install -r requirements.txt
```

### 问题 2: 数据库连接失败

**错误**: `Can't connect to MySQL server`

**解决**:
1. 检查 MySQL 是否运行
```bash
# Windows
services.msc
# 查找 MySQL 服务

# macOS
brew services start mysql

# Linux
sudo systemctl start mysql
```

2. 检查 `.env` 配置
```env
DATABASE_URL=mysql+pymysql://root:password@localhost:3306/openings
```

### 问题 3: 前端启动失败

**错误**: `npm ERR! missing script: dev`

**解决**:
```bash
cd pc_frontend  # 或 app_frontend
npm install
npm run dev
```

### 问题 4: 端口被占用

**错误**: `Port 8000 is already in use`

**解决**:

**Windows**:
```bash
netstat -ano | findstr :8000
taskkill /PID <PID> /F
```

**macOS/Linux**:
```bash
lsof -ti:8000 | xargs kill -9
```

或修改端口:
- 后端: 编辑 `backend/.env` 中的 `PORT`
- PC前端: 编辑 `pc_frontend/vite.config.js` 中的 `server.port`
- 移动端: 编辑 `app_frontend/manifest.json` 中的 `h5.devServer.port`

### 问题 5: 登录失败

**错误**: Enum 不匹配或 bcrypt 错误

**解决**: 参考修复文档
```bash
cd backend

# bcrypt 版本问题
pip uninstall bcrypt -y
pip install bcrypt==4.0.1

# 重新初始化管理员
python init_admin.py --force
```

### 问题 6: 跨域错误

**错误**: `CORS policy: No 'Access-Control-Allow-Origin'`

**解决**: 检查后端 CORS 配置
```python
# backend/main.py
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",  # PC前端
        "http://localhost:8080",  # 移动端
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

## 📊 开发工具推荐

### 后端开发

- **IDE**: PyCharm / VS Code
- **数据库客户端**: MySQL Workbench / DBeaver
- **API 测试**: Postman / Insomnia / Swagger UI

### 前端开发

- **IDE**: VS Code / WebStorm
- **浏览器**: Chrome（推荐）+ Vue DevTools
- **调试**: Vue DevTools Extension

### 移动端开发

- **IDE**: HBuilderX（推荐）/ VS Code
- **模拟器**: Chrome 手机模拟模式
- **小程序**: 微信开发者工具

## 🎯 开发工作流

### 1. 启动所有服务

运行启动脚本或手动启动三个终端。

### 2. 开发新功能

**后端**:
1. 在 `backend/app/api/` 创建路由
2. 在 `backend/app/crud/` 实现数据操作
3. 在 `backend/app/schemas/` 定义数据模型
4. 访问 http://localhost:8000/docs 测试 API

**PC前端**:
1. 在 `pc_frontend/src/views/` 创建页面
2. 在 `pc_frontend/src/api/` 添加 API 方法
3. 在 `pc_frontend/src/router/` 添加路由
4. 浏览器自动刷新查看效果

**移动端**:
1. 在 `app_frontend/pages/` 创建页面
2. 在 `app_frontend/pages.json` 注册页面
3. 在 `app_frontend/api/` 添加 API 方法
4. 浏览器自动刷新查看效果

### 3. 测试

- 后端: 使用 Swagger UI 测试 API
- 前端: 浏览器开发者工具 + Vue DevTools
- 跨端: 测试 PC 和移动端的一致性

### 4. 提交代码

```bash
git add .
git commit -m "feat: 添加新功能"
git push
```

## 🔄 热重载说明

### 后端
- ✅ 修改代码自动重启（uvicorn --reload）
- ⚠️ 修改 `.env` 需手动重启

### PC前端
- ✅ 修改代码自动热重载
- ✅ 修改样式自动更新
- ⚠️ 修改 `vite.config.js` 需重启

### 移动端
- ✅ 修改代码自动热重载（H5）
- ⚠️ 修改 `manifest.json` 需重启
- ⚠️ 修改 `pages.json` 需重启

## 📝 开发检查清单

开始开发前确认:

- [ ] MySQL 服务运行中
- [ ] Python 虚拟环境已激活
- [ ] 后端依赖已安装
- [ ] 前端依赖已安装
- [ ] 数据库已创建并导入数据
- [ ] 管理员账户已初始化
- [ ] `.env` 配置正确
- [ ] 端口未被占用 (8000, 5173, 8080)

## 🎓 学习路径

### 新手开发者

1. **了解项目结构** - 阅读各目录的 README
2. **运行项目** - 按照本指南启动
3. **浏览代码** - 从简单的 CRUD 操作开始
4. **修改样式** - 调整 CSS 看效果
5. **添加功能** - 从小功能开始实践

### 进阶开发

1. **理解架构** - FastAPI + Vue + uni-app
2. **学习 ORM** - SQLAlchemy 使用
3. **掌握状态管理** - Pinia
4. **优化性能** - 缓存、懒加载
5. **部署上线** - Docker、Nginx

## 📚 相关文档

- [后端 API 文档](backend/docs/API.md)
- [枚举修复指南](backend/docs/ENUM_FIX.md)
- [bcrypt 修复指南](backend/docs/BCRYPT_FIX.md)
- [移动端开发指南](app_frontend/docs/DEVELOPMENT.md)

---

**准备好了吗？让我们开始吧！** 🚀

