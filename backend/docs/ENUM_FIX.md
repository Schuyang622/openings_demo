# 枚举值统一修复指南

## 🐛 问题总结

所有枚举类的成员名都需要与数据库值保持一致（使用小写）。

## ✅ 已修复的枚举

### 1. UserRole (用户角色)

```python
# 修复前 ❌
class UserRole(str, enum.Enum):
    USER = "user"
    RECRUITER = "recruiter"
    ADMIN = "admin"

# 修复后 ✅
class UserRole(str, enum.Enum):
    user = "user"
    recruiter = "recruiter"
    admin = "admin"
```

**修改的文件**：
- ✅ `app/models/user.py` - 枚举定义
- ✅ `app/api/deps.py` - `UserRole.admin`
- ✅ `app/crud/user.py` - `UserRole.user`, `UserStatus.active`

### 2. UserStatus (用户状态)

```python
# 修复前 ❌
class UserStatus(str, enum.Enum):
    ACTIVE = "active"
    INACTIVE = "inactive"
    BANNED = "banned"

# 修复后 ✅
class UserStatus(str, enum.Enum):
    active = "active"
    inactive = "inactive"
    banned = "banned"
```

### 3. OpeningType (机会类型)

```python
# 修复前 ❌
class OpeningType(str, enum.Enum):
    GRADUATE_ADMISSION = "graduate_admission"
    INTERNSHIP = "internship"
    FULL_TIME = "full_time"
    POSTDOC = "postdoc"

# 修复后 ✅
class OpeningType(str, enum.Enum):
    graduate_admission = "graduate_admission"
    internship = "internship"
    full_time = "full_time"
    postdoc = "postdoc"
```

### 4. OpeningStatus (机会状态)

```python
# 修复前 ❌
class OpeningStatus(str, enum.Enum):
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"
    EXPIRED = "expired"

# 修复后 ✅
class OpeningStatus(str, enum.Enum):
    pending = "pending"
    approved = "approved"
    rejected = "rejected"
    expired = "expired"
```

**修改的文件**：
- ✅ `app/models/opening.py` - 枚举定义和默认值
- ✅ `app/crud/opening.py` - 所有状态引用
- ✅ `app/api/v1/openings.py` - 状态筛选和判断
- ✅ `app/crud/statistics.py` - 统计查询中的状态

## 📋 修改文件清单

| 文件 | 修改内容 | 状态 |
|------|---------|------|
| `app/models/user.py` | UserRole, UserStatus 枚举定义 | ✅ |
| `app/models/opening.py` | OpeningType, OpeningStatus 枚举定义 | ✅ |
| `app/api/deps.py` | UserRole.admin | ✅ |
| `app/crud/user.py` | UserRole.user, UserStatus.active | ✅ |
| `app/crud/opening.py` | 所有 OpeningStatus 引用 | ✅ |
| `app/api/v1/openings.py` | OpeningStatus.approved | ✅ |
| `app/crud/statistics.py` | 所有 OpeningStatus 引用 | ✅ |

## 🔍 为什么需要这样修改？

### SQLAlchemy Enum 映射规则

当从数据库读取枚举值时：

1. **数据库返回**：`"admin"` (字符串)
2. **SQLAlchemy 查找**：尝试找到成员名为 `"admin"` 的枚举
3. **Python Enum 成员名**：
   - ❌ 只有 `USER`, `RECRUITER`, `ADMIN` → 找不到 `"admin"`
   - ✅ 有 `user`, `recruiter`, `admin` → 找到了！

### 最佳实践

```python
# ✅ 推荐：成员名 = 值
class Status(str, enum.Enum):
    active = "active"
    inactive = "inactive"

# 使用
status = Status.active
print(status.value)  # "active"
print(status.name)   # "active"

# ❌ 不推荐（与数据库映射时）
class Status(str, enum.Enum):
    ACTIVE = "active"
    INACTIVE = "inactive"

# 问题：数据库存 "active"，但成员名是 "ACTIVE"
```

## 🚀 完整修复流程

### 1. 修复 bcrypt 版本

```powershell
pip uninstall bcrypt -y
pip install bcrypt==4.0.1
```

### 2. 枚举值已修复（自动）

所有代码文件已更新完毕。

### 3. 重启后端服务

```powershell
# 停止服务 (Ctrl+C)
python main.py
```

### 4. 初始化管理员

```powershell
python init_admin.py --force
```

### 5. 测试

```powershell
# 测试登录
curl -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d "{\"username\":\"admin\",\"password\":\"admin123\"}"
```

## ✅ 验证修复成功

所有以下操作应该正常工作：

- ✅ 用户登录
- ✅ 创建用户
- ✅ 提交机会
- ✅ 查询机会
- ✅ 审核机会
- ✅ 统计数据

## 📝 一键修复命令

```powershell
# 在 backend 目录执行
pip uninstall bcrypt -y
pip install bcrypt==4.0.1
python init_admin.py --force
python main.py
```

现在所有枚举问题都已修复！🎉

