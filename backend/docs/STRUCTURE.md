# Openings Platform 项目结构说明

```
backend/
│
├── app/                          # 应用主目录
│   ├── __init__.py              # 应用初始化
│   │
│   ├── api/                     # API路由层
│   │   ├── __init__.py         # API路由初始化
│   │   ├── deps.py             # API依赖项（认证、权限等）
│   │   └── v1/                 # API v1版本
│   │       ├── __init__.py     # v1路由初始化
│   │       ├── users.py        # 用户认证相关API
│   │       ├── openings.py     # 机会管理API（用户侧）
│   │       ├── admin.py        # 管理员机会管理API
│   │       └── statistics.py   # 数据统计API
│   │
│   ├── core/                    # 核心配置模块
│   │   ├── __init__.py         # 核心模块初始化
│   │   ├── config.py           # 应用配置（环境变量加载）
│   │   ├── database.py         # 数据库连接和会话管理
│   │   └── security.py         # 安全模块（密码加密、JWT）
│   │
│   ├── crud/                    # 数据库操作层（CRUD）
│   │   ├── __init__.py         # CRUD初始化
│   │   ├── user.py             # 用户相关数据库操作
│   │   ├── opening.py          # 机会相关数据库操作
│   │   └── statistics.py       # 统计相关数据库操作
│   │
│   ├── models/                  # 数据库模型（ORM）
│   │   ├── __init__.py         # 模型初始化
│   │   ├── user.py             # 用户表模型
│   │   ├── opening.py          # 机会表模型
│   │   └── statistics.py       # 统计表模型（浏览、点击、日志）
│   │
│   ├── schemas/                 # Pydantic数据模型
│   │   ├── __init__.py         # Schema初始化
│   │   ├── common.py           # 通用响应模型
│   │   ├── user.py             # 用户相关Schema
│   │   ├── opening.py          # 机会相关Schema
│   │   └── statistics.py       # 统计相关Schema
│   │
│   └── utils/                   # 工具函数
│       └── __init__.py         # 工具模块初始化
│
├── database/                    # 数据库相关文件
│   └── init.sql                # 数据库初始化SQL脚本
│
├── docs/                        # 文档目录
│   ├── API.md                  # API使用文档
│   └── DEPLOYMENT.md           # 部署指南
│
├── logs/                        # 日志目录（运行时创建）
│
├── uploads/                     # 上传文件目录（运行时创建）
│
├── main.py                      # 应用主入口
├── requirements.txt             # Python依赖清单
├── .env.example                # 环境变量示例
├── .gitignore                  # Git忽略文件
├── README.md                   # 项目说明
├── start.sh                    # Linux/Mac启动脚本
├── start.bat                   # Windows启动脚本
└── test_api.py                 # API测试文件
```

## 模块说明

### 1. API层 (`app/api/`)
负责处理HTTP请求和响应，定义所有的API端点。

**主要文件：**
- `deps.py`: 提供认证、权限验证等依赖项
- `v1/users.py`: 用户注册、登录、信息管理
- `v1/openings.py`: 机会列表、详情、提交、浏览/点击记录
- `v1/admin.py`: 管理员审核、编辑、删除机会
- `v1/statistics.py`: 数据统计和监控

### 2. 核心层 (`app/core/`)
提供应用的核心功能和配置。

**主要文件：**
- `config.py`: 从环境变量加载配置
- `database.py`: 数据库引擎和会话管理
- `security.py`: 密码加密（bcrypt）和JWT令牌处理

### 3. 数据库操作层 (`app/crud/`)
封装所有数据库操作，提供简洁的CRUD接口。

**主要文件：**
- `user.py`: 用户的增删改查
- `opening.py`: 机会的增删改查、筛选、审核
- `statistics.py`: 浏览/点击记录、统计数据、审计日志

### 4. 模型层 (`app/models/`)
定义SQLAlchemy ORM模型，映射数据库表。

**主要文件：**
- `user.py`: User模型（用户表）
- `opening.py`: Opening模型（机会表）
- `statistics.py`: OpeningView、OpeningClick、Statistics、AuditLog模型

### 5. Schema层 (`app/schemas/`)
定义Pydantic数据模型，用于请求验证和响应序列化。

**主要文件：**
- `common.py`: 通用响应格式
- `user.py`: 用户注册、登录、更新等数据模型
- `opening.py`: 机会创建、更新、查询等数据模型
- `statistics.py`: 统计数据模型

### 6. 数据库 (`database/`)
包含数据库初始化脚本。

**主要文件：**
- `init.sql`: 创建所有表、索引、视图和存储过程

### 7. 文档 (`docs/`)
项目文档。

**主要文件：**
- `API.md`: 详细的API使用文档
- `DEPLOYMENT.md`: 部署和运维指南

## 数据流

```
请求 → API路由 → 依赖项（认证/权限） → CRUD操作 → 数据库模型 → 数据库
                                                              ↓
响应 ← Pydantic Schema（序列化） ←←←←←←←←←←←←←←←←←←←←←←←←←←←←←
```

## 架构特点

1. **分层架构**: 清晰的分层结构，职责分明
2. **依赖注入**: 使用FastAPI的Depends实现依赖注入
3. **ORM**: 使用SQLAlchemy进行数据库操作
4. **数据验证**: Pydantic自动验证请求数据
5. **RESTful**: 遵循RESTful API设计规范
6. **可扩展**: 模块化设计，易于扩展新功能

## 开发流程

### 添加新功能的步骤：

1. **定义数据库模型** (`app/models/`)
   - 创建SQLAlchemy模型类
   - 定义字段和关系

2. **定义Pydantic Schema** (`app/schemas/`)
   - 创建请求/响应数据模型
   - 定义验证规则

3. **实现CRUD操作** (`app/crud/`)
   - 编写数据库操作函数
   - 实现业务逻辑

4. **创建API端点** (`app/api/v1/`)
   - 定义路由和处理函数
   - 使用依赖项进行认证和权限验证

5. **更新数据库** (`database/`)
   - 修改或添加SQL脚本

6. **编写测试** (`test_api.py`)
   - 添加单元测试和集成测试

## 配置管理

所有配置通过环境变量管理（`.env`文件）：

- 数据库连接信息
- JWT密钥
- CORS配置
- 文件上传配置
- 日志配置

## 安全考虑

1. **密码加密**: 使用bcrypt加密存储
2. **JWT认证**: 使用JWT令牌进行身份验证
3. **权限控制**: 基于角色的访问控制（RBAC）
4. **SQL注入防护**: 使用ORM参数化查询
5. **CORS配置**: 限制跨域请求来源
6. **审计日志**: 记录所有重要操作

## 性能优化

1. **数据库索引**: 为常用查询字段添加索引
2. **连接池**: 使用SQLAlchemy连接池
3. **分页查询**: 避免一次加载大量数据
4. **异步处理**: FastAPI支持异步端点
5. **缓存策略**: 可集成Redis缓存热点数据

## 扩展建议

1. **添加缓存层**: 使用Redis缓存统计数据
2. **消息队列**: 使用Celery处理异步任务
3. **文件存储**: 集成OSS对象存储
4. **全文搜索**: 集成Elasticsearch
5. **API限流**: 添加速率限制中间件
6. **监控告警**: 集成Prometheus + Grafana

