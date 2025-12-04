# 快速修复指南

## 问题：密码哈希损坏

数据库中的密码哈希格式错误，需要彻底删除并重新创建。

## 🚀 快速修复步骤（3步）

### 步骤 1：停止后端服务

在运行后端的终端中按 `Ctrl+C` 停止服务。

### 步骤 2：清理数据库

打开一个新的 PowerShell 终端，执行：

```powershell
mysql -u root -p openings_db
```

输入MySQL密码后，执行：

```sql
DELETE FROM users WHERE username = 'admin';
exit;
```

### 步骤 3：重新创建管理员

在 backend 目录下运行：

```powershell
cd backend
python init_admin.py
```

看到提示时输入 `y`（如果提示）。

### 步骤 4：重启后端服务

```powershell
python main.py
```

### 步骤 5：测试登录

访问 http://localhost:5173，点击 Post，使用：
- 用户名: `admin`  
- 密码: `admin123`

## 🔍 问题根源

数据库初始化脚本中的密码哈希值格式不正确。bcrypt 哈希必须：
- 精确 60 个字符
- 格式：`$2b$12$...`
- 通过 Python 的 passlib 库生成

SQL 中硬编码的哈希值在某些环境下无效。

## ✅ 为什么 init_admin.py 脚本能解决？

该脚本：
1. 使用应用程序相同的密码加密函数
2. 确保哈希格式与 passlib 版本兼容
3. 直接写入数据库，避免 SQL 转义问题

## 📝 完整命令序列

复制粘贴执行：

```powershell
# 1. 登录 MySQL 并删除用户
mysql -u root -p -e "DELETE FROM users WHERE username = 'admin';" openings_db

# 2. 重新创建管理员
cd backend
python init_admin.py

# 3. 重启服务
python main.py
```

完成！🎉

