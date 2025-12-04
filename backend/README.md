# Openings 平台后端系统

基于 FastAPI 开发的机会发布和管理平台后端服务。

## 功能模块

1. **机会管理（Openings）**
   - 机会列表查询（支持筛选、搜索、排序）
   - 机会详情查看
   - 机会发布提交
   - 机会审核管理

2. **用户管理（Users）**
   - 用户注册和登录
   - 用户信息管理
   - 权限控制

3. **数据统计（Statistics）**
   - 实时数据监控
   - 浏览和点击统计
   - 每日数据汇总

4. **审计日志（Audit Logs）**
   - 操作记录追踪
   - 安全审计

## 技术栈

- **Web框架**: FastAPI 0.109.0
- **数据库**: MySQL 8.0+ / MariaDB 10.5+
- **ORM**: SQLAlchemy 2.0
- **认证**: JWT (python-jose)
- **密码加密**: bcrypt
- **数据验证**: Pydantic v2

## 快速开始

### 1. 环境要求

- Python 3.9+
- MySQL 8.0+ 或 MariaDB 10.5+

### 2. 安装依赖

```bash
cd backend
pip install -r requirements.txt
```

### 3. 配置环境变量

```bash
cp .env.example .env
# 编辑 .env 文件，填入数据库配置等信息
```

### 4. 初始化数据库

```bash
# 登录MySQL
mysql -u root -p

# 执行初始化脚本
source database/init.sql
```

### 5. 启动服务

```bash
# 开发环境
python main.py

# 或使用 uvicorn
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### 6. 访问API文档

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 项目结构

```
backend/
├── app/
│   ├── api/              # API路由
│   │   ├── v1/
│   │   │   ├── openings.py
│   │   │   ├── users.py
│   │   │   ├── admin.py
│   │   │   └── statistics.py
│   │   └── deps.py       # 依赖项
│   ├── core/             # 核心配置
│   │   ├── config.py
│   │   ├── database.py
│   │   └── security.py
│   ├── crud/             # 数据库操作
│   ├── models/           # 数据库模型
│   ├── schemas/          # Pydantic模型
│   └── utils/            # 工具函数
├── database/
│   └── init.sql          # 数据库初始化脚本
├── docs/                 # 文档目录
│   ├── API.md           # API使用文档
│   ├── DEPLOYMENT.md    # 部署指南
│   └── STRUCTURE.md     # 项目结构说明
├── logs/                 # 日志目录
├── uploads/              # 上传文件目录
├── .env.example          # 环境变量示例
├── .gitignore
├── main.py               # 应用入口
├── requirements.txt      # 依赖清单
├── start.sh              # Linux/Mac启动脚本
├── start.bat             # Windows启动脚本
├── test_api.py           # API测试
└── README.md
```

详细的项目结构说明请查看 [docs/STRUCTURE.md](docs/STRUCTURE.md)

## API概览

### 用户侧API

- `GET /api/v1/openings` - 获取机会列表（支持筛选）
- `GET /api/v1/openings/{id}` - 获取机会详情
- `POST /api/v1/openings/{id}/view` - 记录浏览
- `POST /api/v1/openings/{id}/click` - 记录点击
- `POST /api/v1/openings/submit` - 提交新机会

### 管理员API

- `GET /api/v1/admin/openings` - 管理机会列表
- `PUT /api/v1/admin/openings/{id}` - 更新机会
- `DELETE /api/v1/admin/openings/{id}` - 删除机会
- `POST /api/v1/admin/openings/{id}/approve` - 批准机会
- `POST /api/v1/admin/openings/{id}/reject` - 拒绝机会
- `GET /api/v1/admin/statistics` - 获取统计数据

## 默认管理员账号

- 用户名: `admin`
- 密码: `admin123`

**⚠️ 生产环境请立即修改默认密码！**

## 开发指南

遵循以下原则：
- KISS原则（Keep It Simple, Stupid）
- SOLID原则
- 单一职责原则
- 第一性原理

代码规范：
- 每个类和函数必须包含详细的文档字符串
- 单文件代码不超过200行，超过需重构
- 明确区分开发、测试、生产环境
- 禁止在开发和生产环境使用Mock数据

## 文档

- [API使用文档](docs/API.md) - 详细的API接口说明
- [部署指南](docs/DEPLOYMENT.md) - 生产环境部署和运维
- [项目结构](docs/STRUCTURE.md) - 详细的项目架构说明

## 数据库Schema

项目使用MySQL数据库，主要数据表包括：

1. **users** - 用户表（存储用户账户信息）
2. **openings** - 机会表（存储招聘/招生机会）
3. **opening_views** - 浏览记录表
4. **opening_clicks** - 点击记录表
5. **statistics** - 每日统计表
6. **audit_logs** - 审计日志表

详细的表结构请查看 [database/init.sql](database/init.sql)

## 测试

```bash
# 安装测试依赖
pip install httpx pytest pytest-asyncio

# 运行测试
pytest test_api.py -v
```

## 常见问题

### 1. 数据库连接失败

检查 `.env` 文件中的数据库配置是否正确，确保MySQL服务已启动。

### 2. 端口被占用

修改 `.env` 文件中的 `APP_PORT` 配置，或终止占用8000端口的进程。

### 3. 导入错误

确保已激活虚拟环境并安装了所有依赖：
```bash
source venv/bin/activate  # Linux/Mac
pip install -r requirements.txt
```

## 贡献指南

1. Fork项目
2. 创建功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启Pull Request

## 许可证

MIT License

## 联系方式

如有问题或建议，请通过以下方式联系：
- 提交Issue
- 查看API文档：http://localhost:8000/docs
- 查看项目文档：[docs/](docs/)

