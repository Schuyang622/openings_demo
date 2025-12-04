# API 使用文档

## 概述

Openings Platform API 提供了完整的机会发布和管理功能。所有API端点都遵循RESTful设计规范。

## 基础信息

- **Base URL**: `http://localhost:8000/api/v1`
- **认证方式**: JWT Bearer Token
- **内容类型**: `application/json`

## 认证

### 1. 用户注册

```http
POST /api/v1/auth/register
Content-Type: application/json

{
  "username": "testuser",
  "email": "test@example.com",
  "password": "password123"
}
```

**响应示例：**
```json
{
  "code": 200,
  "message": "注册成功",
  "data": {
    "id": 1,
    "username": "testuser",
    "email": "test@example.com",
    "role": "user",
    "status": "active",
    "created_at": "2024-01-01T00:00:00Z"
  }
}
```

### 2. 用户登录

```http
POST /api/v1/auth/login
Content-Type: application/json

{
  "username": "testuser",
  "password": "password123"
}
```

**响应示例：**
```json
{
  "code": 200,
  "message": "登录成功",
  "data": {
    "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
    "token_type": "bearer"
  }
}
```

### 3. 获取当前用户信息

```http
GET /api/v1/auth/me
Authorization: Bearer <your_token>
```

## 机会管理（用户侧）

### 1. 获取仪表盘统计

```http
GET /api/v1/openings/stats
```

**响应示例：**
```json
{
  "code": 200,
  "message": "获取成功",
  "data": {
    "total_listings": 150,
    "updated_today": 5,
    "last_refresh": "2024-01-01T12:00:00Z",
    "pending_count": 10,
    "approved_count": 130,
    "rejected_count": 10
  }
}
```

### 2. 获取机会列表

```http
GET /api/v1/openings?page=1&page_size=15&type=internship&search=AI
```

**查询参数：**
- `type`: 机会类型（graduate_admission, internship, full_time, postdoc）
- `location`: 地点筛选
- `research_field`: 研究领域
- `funding_stage`: 融资轮次
- `search`: 搜索关键词
- `page`: 页码（默认1）
- `page_size`: 每页数量（默认15）
- `sort_by`: 排序字段（默认created_at）
- `sort_order`: 排序方向（asc/desc，默认desc）

**响应示例：**
```json
{
  "code": 200,
  "message": "获取成功",
  "data": {
    "items": [
      {
        "id": 1,
        "position_title": "AI/ML Intern",
        "company_name": "Tech Company",
        "type": "internship",
        "location": "Tokyo, Japan",
        "description": "We are looking for...",
        "submission_email": "jobs@company.com",
        "tags": ["Internship", "AI"],
        "view_count": 100,
        "created_at": "2024-01-01T00:00:00Z",
        "author": {
          "id": 1,
          "username": "recruiter",
          "avatar_url": "https://..."
        }
      }
    ],
    "total": 50,
    "page": 1,
    "page_size": 15,
    "total_pages": 4
  }
}
```

### 3. 获取机会详情

```http
GET /api/v1/openings/{opening_id}
```

### 4. 记录浏览

```http
POST /api/v1/openings/{opening_id}/view
```

### 5. 记录点击

```http
POST /api/v1/openings/{opening_id}/click
```

### 6. 提交新机会

```http
POST /api/v1/openings/submit
Authorization: Bearer <your_token>
Content-Type: application/json

{
  "position_title": "PhD Position in NLP",
  "company_name": "University ABC",
  "type": "graduate_admission",
  "location": "Boston, USA",
  "remote_allowed": false,
  "description": "Full description here...",
  "requirements": "PhD in CS or related field",
  "submission_email": "professor@university.edu",
  "apply_url": "https://apply.university.edu",
  "research_field": "NLP",
  "tags": ["NLP", "PhD"]
}
```

## 管理员API

### 1. 获取所有机会（含待审核）

```http
GET /api/v1/admin/openings?status=pending
Authorization: Bearer <admin_token>
```

### 2. 批准机会

```http
POST /api/v1/admin/openings/{opening_id}/approve
Authorization: Bearer <admin_token>
```

### 3. 拒绝机会

```http
POST /api/v1/admin/openings/{opening_id}/reject
Authorization: Bearer <admin_token>
Content-Type: application/json

{
  "reason": "内容不符合要求"
}
```

### 4. 更新机会

```http
PUT /api/v1/admin/openings/{opening_id}
Authorization: Bearer <admin_token>
Content-Type: application/json

{
  "position_title": "Updated Title",
  "description": "Updated description"
}
```

### 5. 删除机会

```http
DELETE /api/v1/admin/openings/{opening_id}
Authorization: Bearer <admin_token>
```

## 统计数据API（管理员）

### 1. 获取仪表盘统计

```http
GET /api/v1/admin/statistics/dashboard
Authorization: Bearer <admin_token>
```

### 2. 获取单个机会统计

```http
GET /api/v1/admin/statistics/opening/{opening_id}
Authorization: Bearer <admin_token>
```

**响应示例：**
```json
{
  "code": 200,
  "message": "获取成功",
  "data": {
    "opening_id": 1,
    "view_count": 150,
    "click_count": 30,
    "conversion_rate": 20.0
  }
}
```

### 3. 获取每日统计

```http
GET /api/v1/admin/statistics/daily?days=30
Authorization: Bearer <admin_token>
```

### 4. 获取审计日志

```http
GET /api/v1/admin/statistics/audit-logs?limit=100
Authorization: Bearer <admin_token>
```

## 错误响应

所有API错误都遵循统一格式：

```json
{
  "code": 400,
  "message": "错误描述",
  "detail": "详细错误信息"
}
```

**常见错误码：**
- `400`: 请求参数错误
- `401`: 未授权（未登录或令牌无效）
- `403`: 禁止访问（权限不足）
- `404`: 资源不存在
- `500`: 服务器内部错误

## 测试工具

### 使用 curl

```bash
# 登录
curl -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"admin123"}'

# 使用令牌请求
curl http://localhost:8000/api/v1/auth/me \
  -H "Authorization: Bearer <your_token>"
```

### 使用 Postman

1. 导入API文档：访问 `http://localhost:8000/docs`
2. 点击右上角的 "Export" 导出OpenAPI规范
3. 在Postman中导入该规范文件

## 开发建议

1. **分页**: 列表接口建议使用分页，避免一次加载过多数据
2. **缓存**: 统计数据可以缓存以提高性能
3. **限流**: 生产环境建议添加API限流保护
4. **监控**: 建议使用日志和监控工具追踪API调用情况

