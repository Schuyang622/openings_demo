# Openings Platform - PC Frontend

基于 Vue 3 + Vite 开发的 Openings 平台前端应用。

## 功能特性

- ✅ 机会列表展示（表格形式）
- ✅ 实时统计数据（总数、今日更新、最后刷新）
- ✅ 强大的筛选功能（按类型、关键词搜索）
- ✅ 排序功能（按时间、浏览量等）
- ✅ 分页加载
- ✅ 响应式设计
- ✅ 与后端API集成

## 技术栈

- **框架**: Vue 3 (Composition API)
- **构建工具**: Vite 5
- **路由**: Vue Router 4
- **状态管理**: Pinia
- **HTTP客户端**: Axios
- **样式**: SCSS
- **日期处理**: Day.js

## 快速开始

### 1. 安装依赖

```bash
cd pc_frontend
npm install
```

### 2. 启动开发服务器

```bash
npm run dev
```

应用将在 http://localhost:5173 启动

### 3. 构建生产版本

```bash
npm run build
```

构建产物将生成在 `dist/` 目录

## 项目结构

```
pc_frontend/
├── src/
│   ├── api/              # API接口封装
│   │   └── index.js      # Axios配置和API方法
│   ├── router/           # 路由配置
│   │   └── index.js      # Vue Router配置
│   ├── styles/           # 全局样式
│   │   └── main.scss     # 基础样式重置
│   ├── views/            # 页面组件
│   │   └── OpeningsView.vue  # 机会列表页
│   ├── App.vue           # 根组件
│   └── main.js           # 应用入口
├── index.html            # HTML模板
├── package.json          # 项目配置
├── vite.config.js        # Vite配置
└── README.md
```

## 页面说明

### 机会列表页 (OpeningsView.vue)

**核心功能**:
- 顶部导航栏（Logo、搜索框、Post按钮）
- 统计数据展示（总列表数、今日更新、最后刷新）
- 筛选标签（All、Graduate Admission、Internships）
- 排序选择器
- 机会列表表格（7列）：
  - Position（职位名称、公司、标签）
  - Location（地点图标+文本）
  - Description（描述文本，150字截断）
  - Submission Email（邮箱链接）
  - Publisher（用户头像）
  - Time（创建时间，可点击排序）
  - Source（Apply按钮+来源平台）
- 分页控制

**数据流**:
1. 页面加载时获取统计数据和机会列表
2. 用户操作（筛选、搜索、排序）触发数据重新加载
3. 点击Apply按钮记录点击行为并跳转
4. 支持防抖搜索（500ms延迟）

## API集成

### 配置代理

在 `vite.config.js` 中已配置代理：

```javascript
server: {
  port: 5173,
  proxy: {
    '/api': {
      target: 'http://localhost:8000',
      changeOrigin: true
    }
  }
}
```

### API方法

在 `src/api/index.js` 中封装了所有API调用：

```javascript
// 获取统计数据
openingsAPI.getStats()

// 获取机会列表
openingsAPI.getList({ page, page_size, type, search })

// 记录点击
openingsAPI.recordClick(id)
```

## 样式说明

### 设计系统

**颜色**:
- 主色：`#2563eb` (蓝色)
- 深色：`#1f2937` (表头背景)
- 灰色系列：`#f5f7fa`, `#e5e7eb`, `#6b7280`, `#9ca3af`

**圆角**:
- 小：`0.375rem` (6px)
- 中：`0.5rem` (8px)
- 大：`0.75rem` (12px)

**间距**:
使用 0.25rem 基础单位的倍数

**阴影**:
- 卡片：`0 1px 3px rgba(0, 0, 0, 0.1)`
- 悬停：`0 4px 12px rgba(37, 99, 235, 0.3)`

### 响应式

目前针对桌面端优化（1400px最大宽度），移动端适配可后续添加。

## 开发建议

### 添加新页面

1. 在 `src/views/` 创建新的 Vue 组件
2. 在 `src/router/index.js` 添加路由
3. 在导航栏添加链接

### 添加新API

1. 在 `src/api/index.js` 添加新方法
2. 使用 axios 实例进行请求
3. 响应拦截器会自动处理 `response.data`

### 状态管理

如需全局状态，使用 Pinia：

```javascript
// stores/user.js
import { defineStore } from 'pinia'

export const useUserStore = defineStore('user', {
  state: () => ({
    user: null,
    token: null
  }),
  actions: {
    setUser(user) {
      this.user = user
    }
  }
})
```

## 环境变量

如需配置环境变量，创建 `.env` 文件：

```env
VITE_API_BASE_URL=http://localhost:8000
```

在代码中使用：

```javascript
const apiUrl = import.meta.env.VITE_API_BASE_URL
```

## 常见问题

### 1. API请求失败

确保后端服务已启动：
```bash
cd backend
python main.py
```

### 2. 端口被占用

修改 `vite.config.js` 中的端口：
```javascript
server: {
  port: 5174  // 改为其他端口
}
```

### 3. 样式不生效

确保已安装 SCSS：
```bash
npm install -D sass
```

## 后续优化

- [ ] 添加用户认证（登录/注册）
- [ ] 机会详情页面
- [ ] 机会发布表单
- [ ] 移动端适配
- [ ] 骨架屏加载
- [ ] 错误边界处理
- [ ] 单元测试
- [ ] E2E测试

## 许可证

MIT License

