# 快速开始指南

本指南将帮助您在5分钟内启动并运行Openings Platform后端服务。

## 前置要求

在开始之前，请确保您的系统已安装：

- ✅ Python 3.9 或更高版本
- ✅ MySQL 8.0 或 MariaDB 10.5+
- ✅ Git（可选，用于克隆项目）

## 步骤1：准备项目文件

如果您是从源码开始：

```bash
# 进入backend目录
cd backend
```

## 步骤2：安装Python依赖

### Linux/Mac:

```bash
# 创建虚拟环境（推荐）
python3 -m venv venv

# 激活虚拟环境
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt
```

### Windows:

```bash
# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt
```

## 步骤3：配置环境变量

创建 `.env` 文件：

```bash
# Linux/Mac
cp .env.example .env

# Windows
copy .env.example .env
```

编辑 `.env` 文件，修改数据库配置：

```ini
# 数据库配置
DATABASE_HOST=localhost
DATABASE_PORT=3306
DATABASE_USER=root
DATABASE_PASSWORD=你的MySQL密码
DATABASE_NAME=openings_db

# JWT密钥（生产环境请修改）
SECRET_KEY=请修改为随机字符串

# 其他配置保持默认即可
```

## 步骤4：初始化数据库

### 方式1：使用MySQL命令行

```bash
# 登录MySQL
mysql -u root -p

# 在MySQL中执行
source database/init.sql

# 或者
\. database/init.sql

# 退出MySQL
exit
```

### 方式2：使用文件导入

```bash
mysql -u root -p < database/init.sql
```

## 步骤5：启动服务

### 方式1：使用启动脚本（推荐）

**Linux/Mac:**
```bash
chmod +x start.sh
./start.sh
```

**Windows:**
```bash
start.bat
```

### 方式2：直接运行Python

```bash
python main.py
```

### 方式3：使用uvicorn（开发环境）

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

## 步骤6：验证服务

打开浏览器访问以下地址：

1. **健康检查**: http://localhost:8000/health
   - 应该看到 `{"status": "healthy", ...}`

2. **API文档**: http://localhost:8000/docs
   - 查看交互式API文档（Swagger UI）

3. **根路径**: http://localhost:8000/
   - 查看欢迎信息

## 步骤7：测试API

### 使用Swagger UI（推荐）

1. 访问 http://localhost:8000/docs
2. 展开 `/api/v1/auth/login` 端点
3. 点击 "Try it out"
4. 使用默认管理员账号登录：
   ```json
   {
     "username": "admin",
     "password": "admin123"
   }
   ```
5. 复制返回的 `access_token`
6. 点击页面右上角的 "Authorize" 按钮
7. 输入 `Bearer <your_token>`
8. 现在可以测试其他需要认证的API了

### 使用curl

```bash
# 1. 登录获取token
curl -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"admin123"}'

# 2. 使用token访问API
curl http://localhost:8000/api/v1/openings/stats \
  -H "Authorization: Bearer <your_token>"

# 3. 获取机会列表
curl http://localhost:8000/api/v1/openings
```

## 常见问题

### Q1: 启动时提示"端口被占用"

**解决方案：**
1. 修改 `.env` 文件中的 `APP_PORT` 为其他端口（如8001）
2. 或者找到占用8000端口的进程并终止

```bash
# Linux/Mac
lsof -i :8000
kill -9 <PID>

# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F
```

### Q2: 数据库连接失败

**解决方案：**
1. 确认MySQL服务已启动
2. 检查 `.env` 中的数据库配置是否正确
3. 确认数据库用户有足够权限

```bash
# 检查MySQL服务状态
# Linux
sudo systemctl status mysql

# Mac
brew services list

# Windows
net start MySQL
```

### Q3: 找不到模块错误

**解决方案：**
1. 确认虚拟环境已激活
2. 重新安装依赖

```bash
pip install -r requirements.txt
```

### Q4: 数据库表不存在

**解决方案：**
重新执行数据库初始化脚本：

```bash
mysql -u root -p openings_db < database/init.sql
```

## 下一步

✅ 恭喜！您已成功启动Openings Platform后端服务。

接下来您可以：

1. **查看API文档**: [docs/API.md](API.md)
2. **了解项目结构**: [docs/STRUCTURE.md](STRUCTURE.md)
3. **部署到生产环境**: [docs/DEPLOYMENT.md](DEPLOYMENT.md)
4. **修改默认管理员密码**: 使用 `/api/v1/auth/me` 端点更新密码
5. **开始前端开发**: 连接到 `http://localhost:8000/api/v1`

## 快捷命令参考

```bash
# 激活虚拟环境
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# 启动服务（开发模式）
python main.py

# 启动服务（热重载）
uvicorn main:app --reload

# 运行测试
pytest test_api.py -v

# 查看日志
tail -f logs/*.log        # Linux/Mac
type logs\*.log           # Windows

# 停止服务
Ctrl + C
```

## 获取帮助

如果遇到问题：

1. 查看日志文件：`logs/*.log`
2. 检查 [API文档](API.md)
3. 查看 [部署指南](DEPLOYMENT.md)
4. 访问 http://localhost:8000/docs 查看交互式文档

祝您使用愉快！🎉

