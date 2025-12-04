# 环境变量配置说明

本文档详细说明了Openings Platform后端系统的所有环境变量配置项。

## 配置文件位置

环境变量配置文件位于：`backend/.env`

如果文件不存在，请从示例文件复制：
```bash
cp .env.example .env
```

## 配置项详解

### 应用环境配置

#### APP_ENV
- **说明**: 应用运行环境
- **可选值**: `dev`（开发）、`test`（测试）、`prod`（生产）
- **默认值**: `dev`
- **示例**: `APP_ENV=dev`
- **注意**: 
  - 开发环境会启用热重载和详细日志
  - 生产环境会禁用API文档和敏感信息输出

#### APP_NAME
- **说明**: 应用名称，显示在日志和API文档中
- **默认值**: `Openings Platform`
- **示例**: `APP_NAME=Openings Platform`

#### APP_VERSION
- **说明**: 应用版本号
- **默认值**: `1.0.0`
- **示例**: `APP_VERSION=1.0.0`

#### APP_HOST
- **说明**: 服务监听的主机地址
- **可选值**: 
  - `0.0.0.0` - 监听所有网络接口
  - `127.0.0.1` - 只监听本地（更安全）
- **默认值**: `0.0.0.0`
- **示例**: `APP_HOST=0.0.0.0`

#### APP_PORT
- **说明**: 服务监听的端口
- **默认值**: `8000`
- **示例**: `APP_PORT=8000`
- **注意**: 确保端口未被占用

---

### 数据库配置

#### DATABASE_HOST
- **说明**: MySQL数据库主机地址
- **默认值**: `localhost`
- **示例**: 
  - 本地: `DATABASE_HOST=localhost`
  - 远程: `DATABASE_HOST=192.168.1.100`
  - Docker: `DATABASE_HOST=db`

#### DATABASE_PORT
- **说明**: MySQL数据库端口
- **默认值**: `3306`
- **示例**: `DATABASE_PORT=3306`

#### DATABASE_USER
- **说明**: 数据库用户名
- **默认值**: `root`
- **示例**: `DATABASE_USER=openings_user`
- **安全建议**: 生产环境不要使用root用户

#### DATABASE_PASSWORD
- **说明**: 数据库密码
- **必需**: 是
- **示例**: `DATABASE_PASSWORD=your_secure_password_here`
- **安全建议**: 
  - 使用强密码（至少16位，包含大小写字母、数字和特殊字符）
  - 不要在版本控制中提交密码
  - 定期更换密码

#### DATABASE_NAME
- **说明**: 数据库名称
- **默认值**: `openings_db`
- **示例**: `DATABASE_NAME=openings_db`
- **注意**: 数据库必须已存在（通过init.sql创建）

---

### JWT认证配置

#### SECRET_KEY
- **说明**: JWT令牌加密密钥
- **必需**: 是
- **示例**: `SECRET_KEY=your-secret-key-change-this-in-production`
- **重要**: 
  - ⚠️ 生产环境必须修改默认值
  - 使用强随机字符串（推荐64位以上）
  - 泄露此密钥将导致严重安全问题
- **生成方法**:
  ```bash
  # Python生成随机密钥
  python -c "import secrets; print(secrets.token_urlsafe(64))"
  
  # 或使用OpenSSL
  openssl rand -hex 32
  ```

#### ALGORITHM
- **说明**: JWT加密算法
- **默认值**: `HS256`
- **示例**: `ALGORITHM=HS256`
- **注意**: 一般不需要修改

#### ACCESS_TOKEN_EXPIRE_MINUTES
- **说明**: JWT令牌过期时间（分钟）
- **默认值**: `1440`（24小时）
- **示例**: 
  - 24小时: `ACCESS_TOKEN_EXPIRE_MINUTES=1440`
  - 7天: `ACCESS_TOKEN_EXPIRE_MINUTES=10080`
  - 30天: `ACCESS_TOKEN_EXPIRE_MINUTES=43200`
- **建议**: 根据安全需求调整，建议不超过7天

---

### CORS跨域配置

#### CORS_ORIGINS
- **说明**: 允许跨域请求的来源列表（JSON数组格式）
- **默认值**: `["http://localhost:3000","http://localhost:5173"]`
- **示例**:
  ```bash
  # 开发环境
  CORS_ORIGINS=["http://localhost:3000","http://localhost:5173","http://localhost:8080"]
  
  # 生产环境
  CORS_ORIGINS=["https://www.yourdomain.com","https://app.yourdomain.com"]
  ```
- **安全建议**: 
  - 生产环境只允许实际使用的域名
  - 不要使用 `*` 允许所有域名
  - 包含协议（http/https）

---

### 文件上传配置

#### UPLOAD_DIR
- **说明**: 上传文件存储目录
- **默认值**: `./uploads`
- **示例**: `UPLOAD_DIR=./uploads`
- **注意**: 
  - 确保目录存在或应用有创建权限
  - 生产环境建议使用绝对路径

#### MAX_UPLOAD_SIZE
- **说明**: 最大上传文件大小（字节）
- **默认值**: `5242880`（5MB）
- **示例**: 
  - 5MB: `MAX_UPLOAD_SIZE=5242880`
  - 10MB: `MAX_UPLOAD_SIZE=10485760`
  - 20MB: `MAX_UPLOAD_SIZE=20971520`

---

### 日志配置

#### LOG_LEVEL
- **说明**: 日志级别
- **可选值**: `DEBUG`、`INFO`、`WARNING`、`ERROR`、`CRITICAL`
- **默认值**: `INFO`
- **示例**: 
  - 开发: `LOG_LEVEL=DEBUG`
  - 生产: `LOG_LEVEL=INFO`
- **建议**: 
  - 开发环境使用DEBUG查看详细信息
  - 生产环境使用INFO或WARNING

#### LOG_DIR
- **说明**: 日志文件存储目录
- **默认值**: `./logs`
- **示例**: `LOG_DIR=./logs`
- **注意**: 
  - 确保目录存在或应用有创建权限
  - 生产环境建议使用绝对路径
  - 配置日志轮转避免磁盘占满

---

## 配置示例

### 开发环境配置

```ini
# 开发环境
APP_ENV=dev
APP_NAME=Openings Platform
APP_VERSION=1.0.0
APP_HOST=0.0.0.0
APP_PORT=8000

# 本地数据库
DATABASE_HOST=localhost
DATABASE_PORT=3306
DATABASE_USER=root
DATABASE_PASSWORD=root123
DATABASE_NAME=openings_db

# 弱密钥（仅开发）
SECRET_KEY=dev-secret-key-not-for-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=1440

# 允许本地前端
CORS_ORIGINS=["http://localhost:3000","http://localhost:5173","http://localhost:8080"]

# 本地存储
UPLOAD_DIR=./uploads
MAX_UPLOAD_SIZE=5242880

# 详细日志
LOG_LEVEL=DEBUG
LOG_DIR=./logs
```

### 生产环境配置

```ini
# 生产环境
APP_ENV=prod
APP_NAME=Openings Platform
APP_VERSION=1.0.0
APP_HOST=0.0.0.0
APP_PORT=8000

# 生产数据库
DATABASE_HOST=db.internal.company.com
DATABASE_PORT=3306
DATABASE_USER=openings_prod
DATABASE_PASSWORD=VeryStrongPasswordHere123!@#
DATABASE_NAME=openings_production

# 强随机密钥（必须修改）
SECRET_KEY=xCvBnMkLpOiUyTrEwQaZsXdCfVgBhNjMkL123456789
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=1440

# 只允许生产域名
CORS_ORIGINS=["https://openings.company.com","https://www.company.com"]

# 生产存储
UPLOAD_DIR=/var/www/openings/uploads
MAX_UPLOAD_SIZE=5242880

# 适度日志
LOG_LEVEL=INFO
LOG_DIR=/var/log/openings
```

---

## 安全最佳实践

### 必须修改的配置（生产环境）

1. ✅ `SECRET_KEY` - 使用强随机字符串
2. ✅ `DATABASE_PASSWORD` - 使用强密码
3. ✅ `CORS_ORIGINS` - 只允许实际域名
4. ✅ 默认管理员密码 - 首次登录后修改

### 不要做的事

1. ❌ 不要在代码中硬编码密码
2. ❌ 不要提交 `.env` 文件到版本控制
3. ❌ 不要在生产环境使用默认密钥
4. ❌ 不要允许所有域名跨域访问（`*`）
5. ❌ 不要在生产环境启用详细错误信息

---

## 验证配置

### 1. 检查配置加载

启动应用后，检查日志输出：

```bash
python main.py
```

应该看到类似输出：
```
🚀 Openings Platform v1.0.0 启动中...
📌 环境: dev
🌐 监听: 0.0.0.0:8000
📚 API文档: http://0.0.0.0:8000/docs
✅ 目录初始化完成
```

### 2. 测试数据库连接

```bash
curl http://localhost:8000/health
```

应该返回：
```json
{
  "status": "healthy",
  "app_name": "Openings Platform",
  "version": "1.0.0",
  "environment": "dev"
}
```

### 3. 测试认证

```bash
curl -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"admin123"}'
```

---

## 故障排查

### 配置加载失败

**症状**: 应用无法启动，提示配置错误

**检查**:
1. `.env` 文件是否存在
2. 文件格式是否正确（无多余空格或引号）
3. 必需的配置项是否都已填写

### 数据库连接失败

**症状**: 应用启动失败或API返回数据库错误

**检查**:
1. MySQL服务是否运行
2. 数据库配置是否正确
3. 数据库用户权限是否足够
4. 防火墙是否阻止连接

### JWT认证失败

**症状**: 登录成功但后续请求返回401

**检查**:
1. `SECRET_KEY` 是否正确
2. `ALGORITHM` 是否匹配
3. 令牌是否过期

---

## 参考资源

- [FastAPI配置文档](https://fastapi.tiangolo.com/advanced/settings/)
- [Pydantic Settings](https://pydantic-docs.helpmanual.io/usage/settings/)
- [JWT最佳实践](https://tools.ietf.org/html/rfc8725)

如有问题，请查看 [部署指南](DEPLOYMENT.md) 或 [快速开始指南](QUICKSTART.md)。

