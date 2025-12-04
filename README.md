# Openings Platform - 机会发布平台

一个完整的全栈机会发布平台，支持研究生招生、实习、全职和博士后机会的发布与浏览。

## 🎯 项目简介

Openings Platform 是一个面向学生、教授、HR 和招聘者的机会发布平台，提供：

- 📱 **多端支持**: Web端（PC）+ 移动端（uni-app）
- 🔐 **用户认证**: JWT 令牌认证
- 📊 **数据统计**: 浏览量、点击量、实时统计
- 🔍 **搜索筛选**: 强大的搜索和多维度筛选
- 📝 **内容管理**: 管理员审核机制
- 🎨 **现代化UI**: 响应式设计，美观易用

## 📂 项目结构

```
Openings/
├── backend/              # 后端服务 (FastAPI + MySQL)
│   ├── app/             # 应用代码
│   │   ├── api/        # API 路由
│   │   ├── core/       # 核心配置
│   │   ├── crud/       # 数据库操作
│   │   ├── models/     # 数据模型
│   │   ├── schemas/    # Pydantic 模型
│   │   └── utils/      # 工具函数
│   ├── database/        # 数据库脚本
│   ├── docs/           # 文档
│   └── requirements.txt # Python 依赖
│
├── pc_frontend/         # PC端前端 (Vue 3)
│   ├── src/
│   │   ├── api/        # API 封装
│   │   ├── assets/     # 静态资源
│   │   ├── components/ # 组件
│   │   ├── router/     # 路由
│   │   ├── stores/     # 状态管理
│   │   ├── styles/     # 样式
│   │   └── views/      # 页面
│   └── package.json
│
└── app_frontend/        # 移动端 (uni-app)
    ├── api/            # API 封装
    ├── pages/          # 页面
    ├── static/         # 静态资源
    ├── styles/         # 样式
    ├── utils/          # 工具
    └── manifest.json   # 应用配置
```

## 🚀 快速开始

### 前置要求

- **Python**: 3.10+
- **Node.js**: 16+
- **MySQL**: 8.0+ 或 MariaDB 10.5+
- **npm** 或 **yarn**

### 1️⃣ 数据库设置

```bash
# 登录 MySQL
mysql -u root -p

# 创建数据库
CREATE DATABASE openings CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

# 导入表结构
USE openings;
SOURCE backend/database/init.sql;
```

### 2️⃣ 后端启动

```bash
# 进入后端目录
cd backend

# 创建虚拟环境（推荐）
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate     # Windows

# 安装依赖
pip install -r requirements.txt

# 配置环境变量
cp .env.example .env
# 编辑 .env 文件，设置数据库连接等信息

# 初始化管理员账户
python init_admin.py

# 启动服务
python main.py
```

后端将运行在: http://localhost:8000

API 文档: http://localhost:8000/docs

### 3️⃣ PC前端启动

```bash
# 进入前端目录
cd pc_frontend

# 安装依赖
npm install

# 启动开发服务器
npm run dev
```

访问: http://localhost:5173

### 4️⃣ 移动端启动

使用 HBuilderX（推荐）:
1. 打开 HBuilderX
2. 文件 -> 打开目录 -> 选择 `app_frontend`
3. 运行 -> 运行到浏览器 -> Chrome

或使用命令行:
```bash
cd app_frontend
npm install
npm run dev:h5
```

访问: http://localhost:8080

## 🔐 默认账户

管理员账户：
- **用户名**: `admin`
- **密码**: `admin123`

⚠️ **重要**: 生产环境请立即修改默认密码！

## 📱 功能特性

### 用户端功能

#### 求职者/学生
- ✅ 浏览所有机会列表
- ✅ 按类型、位置、公司筛选
- ✅ 关键词搜索
- ✅ 查看机会详情
- ✅ 复制申请链接/邮箱
- ✅ 下拉刷新、分页加载

#### 发布者（教授/HR/招聘者）
- ✅ 注册登录
- ✅ 发布新机会
- ✅ 管理自己发布的机会
- ✅ 查看浏览和点击统计

#### 管理员
- ✅ 审核提交的机会
- ✅ 查看平台统计数据
- ✅ 管理用户
- ✅ 查看审计日志

### 技术特性

#### 后端 (FastAPI)
- ✅ RESTful API 设计
- ✅ JWT 身份认证
- ✅ SQLAlchemy ORM
- ✅ Pydantic 数据验证
- ✅ 跨域支持 (CORS)
- ✅ 请求日志和错误处理
- ✅ API 自动文档 (Swagger)

#### PC前端 (Vue 3)
- ✅ Composition API
- ✅ Vue Router 路由管理
- ✅ Pinia 状态管理
- ✅ Axios HTTP 客户端
- ✅ SCSS 样式预处理
- ✅ 响应式设计

#### 移动端 (uni-app)
- ✅ 多平台支持 (H5/小程序/App)
- ✅ 原生组件
- ✅ 条件编译
- ✅ 本地存储
- ✅ 触摸优化

## 📖 文档

详细文档请查看各子项目的 README：

- [后端文档](backend/README.md)
  - [API 接口文档](backend/docs/API.md)
  - [枚举修复指南](backend/docs/ENUM_FIX.md)
  - [bcrypt 修复指南](backend/docs/BCRYPT_FIX.md)
- [PC前端文档](pc_frontend/README.md)
- [移动端文档](app_frontend/README.md)
  - [开发指南](app_frontend/docs/DEVELOPMENT.md)

## 🔧 配置说明

### 后端配置 (.env)

```env
# 数据库配置
DATABASE_URL=mysql+pymysql://user:password@localhost:3306/openings

# JWT 密钥
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=1440

# CORS 配置
CORS_ORIGINS=["http://localhost:5173","http://localhost:8080"]

# 服务器配置
HOST=0.0.0.0
PORT=8000
```

### 前端配置

**PC端** (`pc_frontend/src/api/index.js`):
```javascript
const API_BASE_URL = 'http://localhost:8000/api/v1'
```

**移动端** (`app_frontend/api/index.js`):
```javascript
const BASE_URL = 'http://localhost:8000/api/v1'
```

## 🌐 部署指南

### 后端部署

使用 uvicorn + gunicorn:

```bash
# 安装 gunicorn
pip install gunicorn

# 启动服务
gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

或使用 Docker:

```dockerfile
FROM python:3.10-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "main.py"]
```

### PC前端部署

```bash
# 构建生产版本
npm run build

# 部署 dist 目录到静态服务器
# 如 Nginx、Apache、CDN 等
```

### 移动端部署

**H5版本**:
```bash
npm run build:h5
# 部署 unpackage/dist/build/h5/ 到服务器
```

**小程序**:
1. 使用 HBuilderX 构建
2. 上传到微信公众平台
3. 提交审核

**App**:
1. 使用 HBuilderX 云打包
2. 或配置本地打包环境

## 🐛 故障排查

### 常见问题

#### 1. 后端启动失败

**问题**: `ModuleNotFoundError: No module named 'xxx'`

**解决**:
```bash
pip install -r requirements.txt
```

#### 2. 数据库连接失败

**问题**: `Can't connect to MySQL server`

**解决**:
- 检查 MySQL 是否运行
- 确认 `.env` 中的数据库配置
- 检查用户权限

#### 3. 登录失败 - 枚举错误

**问题**: `'admin' is not among the defined enum values`

**解决**: 参考 [枚举修复指南](backend/docs/ENUM_FIX.md)

#### 4. 登录失败 - bcrypt 错误

**问题**: `password cannot be longer than 72 bytes`

**解决**: 参考 [bcrypt 修复指南](backend/docs/BCRYPT_FIX.md)

```bash
pip uninstall bcrypt -y
pip install bcrypt==4.0.1
python init_admin.py --force
```

#### 5. 前端跨域问题

**解决**: 确保后端 CORS 配置包含前端地址

```python
# backend/main.py
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:8080"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

#### 6. 移动端网络请求失败

**解决**:
- H5: 配置 `manifest.json` 中的代理
- 小程序: 配置合法域名
- App: 检查网络权限

## 📊 数据库架构

主要数据表：

- `users` - 用户信息
- `openings` - 机会信息
- `opening_views` - 浏览记录
- `opening_clicks` - 点击记录
- `statistics` - 统计数据
- `audit_logs` - 审计日志

详细结构见 [init.sql](backend/database/init.sql)

## 🔒 安全性

- ✅ JWT 令牌认证
- ✅ 密码 bcrypt 哈希
- ✅ SQL 注入防护（ORM）
- ✅ XSS 防护（前端转义）
- ✅ CSRF 防护
- ✅ CORS 限制
- ✅ 请求频率限制（可选）

## 🧪 测试

### 后端测试

```bash
cd backend
pytest tests/
```

### 前端测试

```bash
cd pc_frontend
npm run test
```

## 📈 性能优化

- 数据库索引优化
- 查询结果缓存
- 图片懒加载
- 分页加载
- CDN 加速
- Gzip 压缩

## 🤝 贡献指南

欢迎提交 Issue 和 Pull Request！

### 开发流程

1. Fork 项目
2. 创建功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 提交 Pull Request

### 提交规范

```
feat: 新功能
fix: 修复bug
docs: 文档更新
style: 代码格式调整
refactor: 重构
test: 测试
chore: 构建/工具
```

## 📝 TODO

- [ ] 添加单元测试覆盖
- [ ] 实现用户资料编辑
- [ ] 添加收藏/点赞功能
- [ ] 邮件通知系统
- [ ] 数据导出功能
- [ ] 多语言支持
- [ ] 暗黑模式
- [ ] 性能监控

## 📄 License

MIT License

## 👥 作者

Openings Platform Team

## 🙏 致谢

- FastAPI
- Vue.js
- uni-app
- Element Plus
- DCloud

---

**⭐ 如果这个项目对你有帮助，请给它一个星标！**

