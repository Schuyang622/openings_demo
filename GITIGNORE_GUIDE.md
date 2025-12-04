# Git 忽略文件说明

本项目的 `.gitignore` 文件包含了以下内容的忽略规则：

## 📂 文件分类

### 1. 通用文件
- 操作系统生成的文件（.DS_Store, Thumbs.db 等）
- IDE 配置文件（.vscode, .idea 等）
- 临时文件和日志

### 2. 后端（Python/FastAPI）
- Python 编译文件（`__pycache__/`, `*.pyc` 等）
- 虚拟环境（`venv/`, `env/` 等）
- 环境变量文件（`.env`）
- 数据库文件（`*.db`, `*.sqlite`）
- 日志和上传文件
- 依赖相关（`.pytest_cache/`, `.mypy_cache/` 等）

### 3. PC前端（Vue3 + Vite）
- Node 模块（`node_modules/`）
- 构建产物（`dist/`, `build/`）
- Vite 缓存（`.vite/`）
- 环境变量（`.env*`）
- 测试覆盖率（`coverage/`）

### 4. 移动端（uni-app）
- Node 模块（`node_modules/`）
- 编译产物（`unpackage/`, `dist/`）
- HBuilderX 配置（`.hbuilderx/`）
- 小程序相关（`.tea/`）
- 源码映射（`.sourcemap/`）

### 5. 安全敏感文件
- 证书和密钥（`*.pem`, `*.key`, `*.cert`）
- SSH 密钥（`id_rsa*`）
- 本地配置（`config.local.*`）
- 密钥文件（`secrets.*`）

## ⚠️ 注意事项

### 已提交到 Git 的文件
如果某些文件已经被 Git 跟踪，添加到 `.gitignore` 后不会自动删除。需要手动处理：

```bash
# 停止跟踪但保留本地文件
git rm --cached <file>

# 停止跟踪整个目录
git rm -r --cached <directory>

# 提交更改
git add .gitignore
git commit -m "chore: 更新 .gitignore"
```

### 特殊保留文件
以下文件不会被忽略：
- `.gitkeep` - 用于保留空目录
- `.env.example` - 环境变量示例文件
- `README.md` - 项目说明文档

## 📋 清理已跟踪的文件

如果需要清理已经被 Git 跟踪的忽略文件：

```bash
# 1. 提交当前所有更改
git add .
git commit -m "保存当前更改"

# 2. 清除 Git 缓存
git rm -r --cached .

# 3. 重新添加文件（会应用新的 .gitignore）
git add .

# 4. 提交更改
git commit -m "chore: 应用 .gitignore 规则"
```

## 🔍 验证忽略规则

### 检查文件是否被忽略
```bash
git check-ignore -v <file>
```

### 查看所有被忽略的文件
```bash
git status --ignored
```

### 强制添加被忽略的文件
```bash
git add -f <file>
```

## 📝 常见场景

### 环境变量文件
- ❌ 不提交：`.env`（包含真实配置）
- ✅ 提交：`.env.example`（模板文件）

```bash
# 复制示例文件
cp .env.example .env
# 编辑 .env 填入真实配置
```

### 数据库文件
- ❌ 不提交：`*.db`, `*.sqlite`（开发数据库）
- ✅ 提交：`database/init.sql`（建表脚本）

### 依赖目录
- ❌ 不提交：`node_modules/`, `venv/`
- ✅ 提交：`package.json`, `requirements.txt`

### 构建产物
- ❌ 不提交：`dist/`, `build/`, `unpackage/`
- ✅ 提交：源代码文件

## 🛠️ 项目初始化

新克隆项目后需要：

### 后端
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env  # 编辑配置
```

### PC前端
```bash
cd pc_frontend
npm install
```

### 移动端
```bash
cd app_frontend
npm install
```

## 🔒 安全提醒

**永远不要提交以下内容**：
- 🔑 密码、API密钥、密钥
- 💳 支付信息、凭证
- 📧 真实邮件地址列表
- 🗄️ 生产数据库文件
- 🔐 SSL证书和私钥
- 🎫 Token和会话信息

## 📖 相关文档

- [Git 官方文档 - .gitignore](https://git-scm.com/docs/gitignore)
- [GitHub .gitignore 模板](https://github.com/github/gitignore)
- [Python .gitignore](https://github.com/github/gitignore/blob/main/Python.gitignore)
- [Node .gitignore](https://github.com/github/gitignore/blob/main/Node.gitignore)

## 🎯 最佳实践

1. **及早添加** - 项目开始就配置好 .gitignore
2. **定期检查** - 使用 `git status --ignored` 检查
3. **团队统一** - 所有成员使用相同的忽略规则
4. **文档说明** - 在 README 中说明环境配置
5. **模板文件** - 提供 `.env.example` 等模板文件

---

**最后更新**: 2024-12-04

