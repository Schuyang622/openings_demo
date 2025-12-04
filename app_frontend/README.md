# Openings Platform - 移动端应用 (uni-app)

基于 uni-app 框架开发的 Openings 平台移动端应用，支持多端运行（H5、小程序、App）。

## 📱 功能特性

### 核心功能
- ✅ **机会列表** - 浏览所有机会，支持搜索和筛选
- ✅ **机会详情** - 查看详细信息，记录浏览和点击
- ✅ **发布机会** - 登录后可发布新机会
- ✅ **用户登录** - JWT 令牌认证
- ✅ **实时统计** - 总数、今日更新等统计信息

### 特色设计
- 📊 清晰的数据展示
- 🎨 现代化 UI 设计
- 📱 响应式布局
- 🔄 下拉刷新、上拉加载
- 🎯 精准的筛选和搜索
- 💾 本地存储 token

## 🚀 快速开始

### 环境要求

- Node.js 14+
- HBuilderX (推荐) 或 Vue CLI
- 后端服务运行在 http://localhost:8000

### 安装依赖

使用 HBuilderX 打开项目，会自动处理依赖。

如果使用命令行：

```bash
npm install
```

### 开发模式

#### 方式一：使用 HBuilderX（推荐）

1. 使用 HBuilderX 打开 `app_frontend` 目录
2. 点击菜单：运行 -> 运行到浏览器 -> Chrome
3. 或运行到微信开发者工具
4. 或运行到手机模拟器

#### 方式二：命令行（H5）

```bash
npm run dev:h5
```

访问：http://localhost:8080

### 构建生产版本

#### H5版本
```bash
npm run build:h5
```

#### 微信小程序
```bash
npm run build:mp-weixin
```

#### App
使用 HBuilderX：
1. 运行 -> 发行 -> 原生App-云打包

## 📂 项目结构

```
app_frontend/
├── api/                    # API 接口封装
│   └── index.js           # 请求配置和API方法
├── pages/                 # 页面
│   ├── index/            # 机会列表页
│   │   └── index.vue
│   ├── login/            # 登录页
│   │   └── login.vue
│   ├── post/             # 发布机会页
│   │   └── post.vue
│   └── detail/           # 机会详情页
│       └── detail.vue
├── static/               # 静态资源
│   └── tab-*.png        # 底部导航图标
├── styles/               # 全局样式
│   └── main.scss        # 主样式文件
├── utils/                # 工具函数
│   └── index.js         # 通用工具
├── App.vue              # 应用入口
├── main.js              # 程序入口
├── pages.json           # 页面配置
├── manifest.json        # 应用配置
└── package.json         # 依赖配置
```

## 🎯 页面说明

### 1. 机会列表页 (`pages/index/index.vue`)

**核心功能**：
- 展示所有机会列表
- 顶部搜索栏
- 统计数据展示（总数、今日更新）
- 标签筛选（All、Graduate、Internship等）
- 下拉刷新、上拉加载更多
- 点击卡片查看详情
- 点击 Post 按钮发布机会

**关键方法**：
```javascript
loadStats()        // 加载统计数据
loadOpenings()     // 加载机会列表
handleTabChange()  // 切换筛选标签
handleSearch()     // 执行搜索
handlePost()       // 跳转到发布页（需登录）
handleViewDetail() // 查看详情并记录浏览
handleApply()      // 申请并记录点击
```

### 2. 登录页 (`pages/login/login.vue`)

**核心功能**：
- 用户名/密码登录
- 保存 JWT token
- 游客模式浏览
- 登录后重定向

**默认账号**：
- 用户名：admin
- 密码：admin123

### 3. 发布机会页 (`pages/post/post.vue`)

**核心功能**：
- 完整的表单验证
- 机会类型选择
- 多行文本输入
- 标签管理（添加/删除）
- 薪资范围设置
- 截止日期选择

**表单字段**：
- 必填：类型、职位、公司、位置、描述、邮箱
- 可选：要求、申请链接、截止日期、标签、薪资

### 4. 机会详情页 (`pages/detail/detail.vue`)

**核心功能**：
- 完整的机会信息展示
- 浏览和点击统计
- 作者信息
- 申请操作
- 分享功能

## 🔧 API 配置

### 修改后端地址

编辑 `api/index.js`：

```javascript
const BASE_URL = 'http://localhost:8000/api/v1'  // 修改为实际后端地址
```

### API 方法说明

```javascript
// 机会相关
openingsAPI.getStats()          // 获取统计数据
openingsAPI.getList(params)     // 获取机会列表
openingsAPI.getDetail(id)       // 获取机会详情
openingsAPI.recordView(id)      // 记录浏览
openingsAPI.recordClick(id)     // 记录点击
openingsAPI.submit(data)        // 提交新机会

// 用户认证
authAPI.login(credentials)      // 登录
authAPI.register(userData)      // 注册
authAPI.getCurrentUser()        // 获取当前用户信息
```

## 🎨 样式定制

### 主题颜色

编辑 `styles/main.scss`：

```scss
$primary-color: #2563eb;        // 主色
$secondary-color: #6b7280;      // 次要色
$success-color: #16a34a;        // 成功色
$danger-color: #dc2626;         // 危险色
```

### 全局组件样式

- `.btn-primary` - 主按钮
- `.btn-secondary` - 次要按钮
- `.card` - 卡片
- `.input-field` - 输入框
- `.tag` - 标签

## 📱 多端适配

### H5
- 自动适配浏览器
- 支持响应式布局
- 开发时支持热重载

### 微信小程序
1. 修改 `manifest.json` 中的 `mp-weixin.appid`
2. 使用 HBuilderX 运行到微信开发者工具
3. 上传代码到微信公众平台

### App
- 支持 iOS 和 Android
- 使用 HBuilderX 云打包
- 或配置原生开发环境本地打包

## 🔐 权限说明

### 网络权限
```json
"android": {
  "permissions": [
    "<uses-permission android:name=\"android.permission.INTERNET\"/>"
  ]
}
```

### 存储权限
- 自动处理 localStorage
- token 和用户信息本地存储

## 🐛 常见问题

### 1. 跨域问题（H5）

在 `manifest.json` 的 `h5.devServer` 中已配置代理：

```json
"proxy": {
  "/api": {
    "target": "http://localhost:8000",
    "changeOrigin": true
  }
}
```

生产环境需要配置 CORS。

### 2. 图片加载失败

确保头像 URL 可访问，或使用默认头像服务：
```javascript
getDefaultAvatar(username)  // 使用 DiceBear API
```

### 3. Token 过期

自动处理：
- API 返回 401 时清除 token
- 提示用户重新登录
- 跳转到登录页

### 4. 小程序域名配置

需要在微信公众平台配置服务器域名：
- request 合法域名：后端 API 域名
- uploadFile 合法域名：文件上传域名（如需要）

## 📊 性能优化

- 列表虚拟滚动（长列表时考虑）
- 图片懒加载
- 请求防抖和节流
- 本地数据缓存
- 分页加载

## 🔄 更新日志

### v1.0.0 (2024-12-04)
- ✅ 完成基础功能开发
- ✅ 机会列表、详情、发布
- ✅ 用户登录
- ✅ 统计数据展示
- ✅ 搜索和筛选
- ✅ 响应式设计

## 📝 开发规范

### 代码规范
- 使用 ESLint 进行代码检查
- 组件命名采用 PascalCase
- 方法命名采用 camelCase
- 样式采用 BEM 命名规范

### Git 提交规范
```
feat: 新功能
fix: 修复bug
docs: 文档更新
style: 样式调整
refactor: 重构
test: 测试
chore: 构建/工具链
```

## 🤝 贡献指南

欢迎提交 Issue 和 Pull Request！

## 📄 License

MIT License

