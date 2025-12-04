# 新增 Opening 功能使用说明

## 功能概述

已完成前端的新增 opening 功能，包括：
- ✅ 完整的发布表单页面
- ✅ 用户登录认证
- ✅ 表单验证
- ✅ API 集成
- ✅ 路由守卫

## 新增的页面

### 1. PostOpeningView.vue - 发布机会页面

**路径**: `/post`

**功能**:
- 完整的表单，包含所有必需和可选字段
- 实时字符计数
- 动态表单字段（根据类型显示不同选项）
- 标签管理（添加/删除）
- 表单验证
- 提交状态显示
- 成功/错误提示

**表单字段**:

#### 基本信息：
- Position Title (必填) - 最多200字符
- Company / Institution Name (必填) - 最多200字符
- Type (必填) - 下拉选择
  - Graduate Admission
  - Internship
  - Full-time Position
  - Postdoc Position
- Location (必填) - 最多200字符
- Remote work allowed (可选) - 复选框

#### 详细描述：
- Position Description (必填) - 最多2000字符
- Requirements (可选) - 文本域

#### 申请信息：
- Submission Email (必填) - 邮箱格式验证
- Application URL (可选) - URL格式验证
- Company/Personal Homepage (可选) - URL格式验证
- Source Platform (可选) - 最多50字符

#### 分类标签：
- Research Field (可选) - 仅学术职位显示
- Funding Stage (可选) - 仅创业公司职位显示
- Tags (可选) - 最多5个标签

### 2. LoginView.vue - 登录页面

**路径**: `/login`

**功能**:
- 用户名/邮箱登录
- 密码输入
- JWT Token 保存
- 登录后重定向
- 演示账号提示

## 使用流程

### 1. 从列表页点击 Post 按钮

```javascript
// OpeningsView.vue
const handlePost = () => {
  router.push('/post')
}
```

### 2. 自动检查登录状态

路由守卫会检查是否有 token：

```javascript
// router/index.js
router.beforeEach((to, from, next) => {
  if (to.meta.requiresAuth) {
    const token = localStorage.getItem('access_token')
    if (!token) {
      next({
        path: '/login',
        query: { redirect: to.fullPath }
      })
      return
    }
  }
  next()
})
```

### 3. 未登录时跳转到登录页

用户在登录页输入：
- 用户名: `admin`
- 密码: `admin123`

登录成功后自动跳转回 `/post` 页面。

### 4. 填写表单并提交

填写所有必填字段后，点击"Submit Opening"按钮。

### 5. 提交处理

```javascript
// PostOpeningView.vue
const handleSubmit = async () => {
  try {
    const response = await openingsAPI.submit(submitData)
    
    if (response.code === 200) {
      successMessage.value = 'Opening submitted successfully! Waiting for review...'
      
      // 2秒后跳转回列表页
      setTimeout(() => {
        router.push('/')
      }, 2000)
    }
  } catch (error) {
    // 错误处理
  }
}
```

## API 调用

### 登录 API

```javascript
// src/api/index.js
export const authAPI = {
  login(credentials) {
    return api.post('/auth/login', credentials)
  }
}

// 使用
const response = await authAPI.login({
  username: 'admin',
  password: 'admin123'
})

// 保存 token
localStorage.setItem('access_token', response.data.access_token)
```

### 提交 Opening API

```javascript
// src/api/index.js
export const openingsAPI = {
  submit(data) {
    return api.post('/openings/submit', data)
  }
}

// 使用
const response = await openingsAPI.submit({
  position_title: 'AI/ML Intern',
  company_name: 'Google',
  type: 'internship',
  location: 'Tokyo, Japan',
  remote_allowed: true,
  description: 'We are looking for...',
  submission_email: 'jobs@google.com',
  // ... 其他字段
})
```

## 文件修改清单

### 新增文件：
1. ✅ `src/views/PostOpeningView.vue` - 发布机会页面（550+ 行）
2. ✅ `src/views/LoginView.vue` - 登录页面（200+ 行）

### 修改文件：
1. ✅ `src/router/index.js` - 添加路由和守卫
2. ✅ `src/views/OpeningsView.vue` - 修改 Post 按钮处理

## 界面展示

### 发布页面特点：

1. **清晰的分段结构**：
   - Basic Information
   - Description
   - Application Information
   - Categories & Tags

2. **友好的交互**：
   - 实时字符计数
   - 必填标记（红色星号）
   - 字段提示文本
   - 加载动画
   - 成功/错误提示

3. **智能表单**：
   - 根据类型动态显示字段
   - 标签输入支持（按 Enter 添加）
   - URL 和邮箱格式验证

4. **状态管理**：
   - 提交中禁用按钮
   - 显示加载动画
   - 成功后自动跳转
   - 错误提示清晰

## 测试步骤

### 1. 启动后端服务

```bash
cd backend
python main.py
```

### 2. 启动前端服务

```bash
cd pc_frontend
npm run dev
```

### 3. 访问并测试

1. 访问 http://localhost:5173
2. 点击右上角 "Post" 按钮
3. 会跳转到登录页
4. 输入测试账号：
   - 用户名: `admin`
   - 密码: `admin123`
5. 登录成功后自动跳转到发布页面
6. 填写表单（所有带星号的都是必填）
7. 点击 "Submit Opening"
8. 看到成功提示后会自动跳转回列表页

### 4. 验证结果

- 登录管理员后台查看待审核的机会
- 审核通过后在列表页可以看到

## 错误处理

### 1. 未登录

```
错误：Authentication failed
处理：自动跳转到登录页
```

### 2. Token 过期

```
错误：401 Unauthorized
处理：提示重新登录
```

### 3. 表单验证失败

```
错误：400 Bad Request
处理：显示具体错误信息
```

### 4. 网络错误

```
错误：Network error
处理：提示检查网络连接
```

## 样式说明

### 颜色方案：
- 主色：`#2563eb` (蓝色)
- 成功：`#16a34a` (绿色)
- 错误：`#dc2626` (红色)
- 背景：`#f5f7fa` (浅灰)

### 组件样式：
- 圆角：`0.5rem` (8px)
- 间距：使用 0.5rem 倍数
- 阴影：`0 1px 3px rgba(0, 0, 0, 0.1)`
- 过渡：`all 0.2s`

## 后续优化建议

1. **表单增强**：
   - 添加富文本编辑器
   - 图片上传功能
   - 草稿保存功能

2. **用户体验**：
   - 表单自动保存
   - 离开页面确认
   - 字段提示优化

3. **功能扩展**：
   - 预览功能
   - 模板功能
   - 批量导入

4. **移动端适配**：
   - 响应式表单布局
   - 移动端优化输入

## 常见问题

### Q1: 为什么点击 Post 后跳转到登录页？

A: 这是正常的，发布功能需要登录。使用测试账号 admin/admin123 登录即可。

### Q2: 提交后为什么看不到我的机会？

A: 提交的机会需要管理员审核通过后才会显示在列表中。

### Q3: Token 保存在哪里？

A: Token 保存在浏览器的 localStorage 中，键名为 `access_token`。

### Q4: 如何测试不同的表单字段？

A: 选择不同的 "Type"，会动态显示不同的字段。例如选择 "Graduate Admission" 会显示 "Research Field"。

## 总结

✅ 新增 opening 功能已完全实现
✅ 包含登录认证和路由守卫
✅ 表单验证和错误处理完善
✅ 与后端 API 完全集成
✅ 用户体验流畅

现在可以开始测试了！🎉

