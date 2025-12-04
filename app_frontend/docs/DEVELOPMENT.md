# Openings Platform - uni-app 移动端开发指南

## 🎯 项目概述

使用 uni-app 框架开发的 Openings 平台移动端应用，与 PC 端共享相同的后端 API。

## 📦 技术栈

- **框架**: uni-app (Vue 2/3)
- **UI**: 自定义组件 + 原生组件
- **样式**: SCSS
- **状态管理**: 本地 Storage
- **HTTP 客户端**: uni.request (封装)
- **构建工具**: HBuilderX / Vue CLI

## 🔧 开发工具推荐

### HBuilderX（推荐）

**优势**：
- 内置 uni-app 开发环境
- 可视化界面
- 一键运行到各个平台
- 调试方便

**下载**：https://www.dcloud.io/hbuilderx.html

### VS Code + 插件

如果习惯使用 VS Code：

```bash
# 安装插件
- uni-app-snippets
- uni-helper
- Vetur
```

## 🚀 运行项目

### 步骤 1: 确保后端运行

```powershell
cd backend
python main.py
```

后端应运行在：http://localhost:8000

### 步骤 2: 使用 HBuilderX

1. 打开 HBuilderX
2. 文件 -> 打开目录 -> 选择 `app_frontend` 文件夹
3. 运行 -> 运行到浏览器 -> Chrome (或其他浏览器)

### 步骤 3: 访问应用

浏览器会自动打开：http://localhost:8080

## 🎨 页面功能演示

### 1. 机会列表页

**访问路径**: `/pages/index/index`

**功能演示**：
```
1. 查看顶部统计数据（总数、今日更新、刷新时间）
2. 使用搜索框搜索机会
3. 点击标签筛选（All / Graduate / Internship）
4. 下拉刷新列表
5. 滚动到底部加载更多
6. 点击卡片查看详情
7. 点击 Apply 按钮复制联系方式
8. 点击 Post 按钮发布机会（需登录）
```

### 2. 登录页

**访问路径**: `/pages/login/login`

**测试账号**：
```
用户名: admin
密码: admin123
```

**功能演示**：
```
1. 输入用户名和密码
2. 点击 Sign In 登录
3. 登录成功后跳转到列表页
4. 或点击 Browse Openings 以游客模式浏览
```

### 3. 发布机会页

**访问路径**: `/pages/post/post`

**功能演示**：
```
1. 选择机会类型（Graduate / Internship / Full-time / Postdoc）
2. 填写职位标题
3. 填写公司/机构名称
4. 填写位置
5. 填写详细描述
6. 添加要求（可选）
7. 填写申请链接或邮箱
8. 选择截止日期（可选）
9. 添加标签（输入后点击 Add）
10. 设置薪资范围（可选）
11. 点击 Submit Opening 提交
```

### 4. 机会详情页

**访问路径**: `/pages/detail/detail?id={id}`

**功能演示**：
```
1. 查看完整的机会信息
2. 查看浏览和点击统计
3. 查看作者信息
4. 点击 Apply Now 申请
5. 点击 Share 分享
```

## 🔌 API 集成说明

### API 基础配置

文件：`api/index.js`

```javascript
const BASE_URL = 'http://localhost:8000/api/v1'

// 请求拦截器
- 自动添加 Authorization header
- 统一错误处理
- Token 过期处理
```

### API 调用示例

```javascript
// 在页面中引入
import { openingsAPI, authAPI } from '@/api/index.js'

// 调用 API
async loadData() {
  try {
    const response = await openingsAPI.getList({
      page: 1,
      page_size: 10
    })
    
    if (response.code === 200) {
      this.data = response.data.items
    }
  } catch (error) {
    console.error('加载失败:', error)
  }
}
```

### 响应数据格式

所有 API 返回统一格式：

```json
{
  "code": 200,
  "message": "success",
  "data": { ... }
}
```

## 📱 uni-app 条件编译

### 平台判断

```vue
<!-- H5 平台 -->
<!-- #ifdef H5 -->
<view>这段代码只在 H5 平台显示</view>
<!-- #endif -->

<!-- 非 H5 平台 -->
<!-- #ifndef H5 -->
<view>这段代码在除 H5 外的平台显示</view>
<!-- #endif -->

<!-- 微信小程序 -->
<!-- #ifdef MP-WEIXIN -->
<view>微信小程序专用</view>
<!-- #endif -->

<!-- App -->
<!-- #ifdef APP-PLUS -->
<view>App 专用</view>
<!-- #endif -->
```

### JavaScript 条件编译

```javascript
// #ifdef H5
window.open(url, '_blank')
// #endif

// #ifndef H5
uni.navigateTo({ url })
// #endif
```

### 样式条件编译

```scss
/* #ifdef H5 */
.class {
  background: red;
}
/* #endif */

/* #ifndef H5 */
.class {
  background: blue;
}
/* #endif */
```

## 🎯 组件使用说明

### uni-app 内置组件

```vue
<!-- 视图容器 -->
<view></view>           <!-- 相当于 div -->
<scroll-view></scroll-view>  <!-- 可滚动视图 -->
<swiper></swiper>       <!-- 轮播 -->

<!-- 基础内容 -->
<text></text>           <!-- 文本，相当于 span -->
<rich-text></rich-text> <!-- 富文本 -->
<image></image>         <!-- 图片 -->

<!-- 表单组件 -->
<input />               <!-- 输入框 -->
<textarea></textarea>   <!-- 多行输入 -->
<button></button>       <!-- 按钮 -->
<picker></picker>       <!-- 选择器 -->

<!-- 导航 -->
<navigator></navigator> <!-- 页面导航 -->
```

### 自定义组件

所有页面都是独立组件，可以创建更多可复用组件：

```vue
<!-- components/OpeningCard/OpeningCard.vue -->
<template>
  <view class="opening-card">
    <!-- 卡片内容 -->
  </view>
</template>

<script>
export default {
  props: {
    opening: Object
  }
}
</script>
```

使用：
```vue
<opening-card :opening="item" />
```

## 🔄 数据流转

### 1. Storage（本地存储）

```javascript
// 保存
uni.setStorageSync('key', 'value')

// 读取
const value = uni.getStorageSync('key')

// 删除
uni.removeStorageSync('key')

// 清空
uni.clearStorageSync()
```

### 2. 页面传参

```javascript
// 跳转时传参
uni.navigateTo({
  url: '/pages/detail/detail?id=123'
})

// 接收参数
onLoad(options) {
  const id = options.id  // '123'
}
```

### 3. 全局状态（globalData）

```javascript
// App.vue
export default {
  globalData: {
    userInfo: null
  }
}

// 其他页面
const app = getApp()
console.log(app.globalData.userInfo)
```

## 🚀 打包发布

### H5 版本

```bash
# 开发环境
npm run dev:h5

# 生产构建
npm run build:h5
```

构建产物在 `unpackage/dist/build/h5/`

### 微信小程序

1. 修改 `manifest.json`:
```json
"mp-weixin": {
  "appid": "你的小程序 AppID"
}
```

2. 运行到微信开发者工具
3. 在微信开发者工具中点击"上传"
4. 登录微信公众平台提交审核

### App 打包

使用 HBuilderX:
1. 运行 -> 发行 -> 原生App-云打包
2. 选择 Android/iOS
3. 填写应用信息
4. 点击打包

## 🐛 调试技巧

### 1. 控制台日志

```javascript
console.log('普通日志')
console.warn('警告')
console.error('错误')
```

### 2. 条件断点

在 HBuilderX 或浏览器开发者工具中设置断点。

### 3. 网络请求查看

- HBuilderX: 控制台 -> Network
- 浏览器: F12 -> Network

### 4. 真机调试

HBuilderX:
1. 运行 -> 运行到手机或模拟器
2. USB 连接手机
3. 启用开发者模式
4. 查看控制台日志

## 📝 开发检查清单

开发新功能时：

- [ ] 页面在 `pages.json` 中注册
- [ ] API 方法在 `api/index.js` 中定义
- [ ] 使用 uni-app 组件而非 HTML 标签
- [ ] 样式使用 rpx 单位（响应式像素）
- [ ] 处理 token 过期情况
- [ ] 添加加载和错误状态
- [ ] 测试多个平台（H5、小程序）
- [ ] 检查权限配置

## 🎓 学习资源

- uni-app 官方文档: https://uniapp.dcloud.io/
- uni-app 插件市场: https://ext.dcloud.net.cn/
- Vue.js 官方文档: https://vuejs.org/

## 💡 最佳实践

### 1. 命名规范

```javascript
// 页面文件名：小写字母 + 连字符
pages/opening-list/opening-list.vue

// 组件名：PascalCase
components/OpeningCard.vue

// 方法名：camelCase
handleSubmit()
loadOpenings()
```

### 2. 样式单位

```scss
// 使用 rpx（响应式像素）
.box {
  width: 750rpx;  // 全屏宽度
  padding: 30rpx;
  font-size: 28rpx;
}

// 固定单位用 px
.border {
  border: 1px solid #ccc;  // 1物理像素
}
```

### 3. 性能优化

```javascript
// 图片懒加载
<image lazy-load />

// 列表 key
<view v-for="item in list" :key="item.id">

// 避免频繁 setData
this.list = [...this.list, ...newItems]  // ✅
// 而不是多次 push
```

### 4. 错误处理

```javascript
async loadData() {
  try {
    this.loading = true
    const res = await api.getData()
    this.data = res.data
  } catch (error) {
    console.error('加载失败:', error)
    uni.showToast({
      title: '加载失败',
      icon: 'none'
    })
  } finally {
    this.loading = false
  }
}
```

## 🔗 相关链接

- [后端 API 文档](../backend/docs/API.md)
- [PC 前端文档](../pc_frontend/README.md)
- [项目总体说明](../README.md)

