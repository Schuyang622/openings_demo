# uni-app 跨域问题完整解决方案

## 🔍 问题诊断

错误：`Failed to connect to localhost/127.0.0.1:8000`

这说明请求直接发到了后端地址，而不是通过代理。

## 📋 方案 1：使用 Vite + Vue 3（推荐 - 更稳定）

如果 uni-app 代理有问题，可以直接用标准的 Vite 项目（与 pc_frontend 一样）。

### 但首先试试方案 2 和 3

## 🛠️ 方案 2：检查 HBuilderX 配置

### 步骤 1：确认运行模式

**必须运行到浏览器（H5模式）**，而不是运行到模拟器或真机！

在 HBuilderX 中：
1. 点击菜单：运行 -> 运行到浏览器 -> Chrome
2. 不要选择"运行到手机模拟器"或"运行到真机"

### 步骤 2：清除编译缓存

```powershell
# 在 app_frontend 目录下
rmdir /s /q unpackage
```

然后重新运行。

## 🔧 方案 3：手动启动开发服务器（更可靠）

不使用 HBuilderX，手动启动：

### 步骤 1：安装 vue-cli

```powershell
npm install -g @vue/cli
```

### 步骤 2：创建 vue.config.js

创建文件 `app_frontend/vue.config.js`：

```javascript
module.exports = {
  devServer: {
    port: 8080,
    proxy: {
      '/api': {
        target: 'http://localhost:8000',
        changeOrigin: true,
        ws: true,
        logLevel: 'debug'
      }
    }
  },
  transpileDependencies: ['uni-app']
}
```

### 步骤 3：启动服务

```powershell
cd app_frontend

# 如果还没安装依赖
npm install

# 启动开发服务器
npm run dev:h5
```

## 🎯 方案 4：直接修改后端 CORS（临时方案）

如果前面的都不行，可以让后端直接允许跨域：

### 修改 backend/main.py

找到 CORS 配置，添加 `http://localhost:8080`：

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",  # PC前端
        "http://localhost:8080",  # 移动端
        "http://127.0.0.1:8080",  # 移动端（备用）
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

然后在 `app_frontend/api/index.js` 中直接使用完整 URL：

```javascript
const BASE_URL = 'http://localhost:8000/api/v1'
```

重启后端和前端。

## ✅ 验证方法

### 方法 1：检查浏览器控制台

1. 按 F12 打开开发者工具
2. 切换到 Console 标签
3. 输入并回车：

```javascript
console.log(window.location.href)
```

应该看到：
```
http://localhost:8080/...
```

如果是 `file:///` 开头，说明没有运行开发服务器！

### 方法 2：检查 Network 请求

1. F12 -> Network 标签
2. 点击登录
3. 查看请求的 Request URL

**期望（使用代理）**：
```
Request URL: http://localhost:8080/api/v1/auth/login
```

**不对（直接请求）**：
```
Request URL: http://localhost:8000/api/v1/auth/login
```

### 方法 3：测试代理

在浏览器中直接访问：
```
http://localhost:8080/api/v1/openings/stats
```

应该能看到 JSON 数据。如果看到，说明代理工作正常。

## 🚨 常见错误

### 错误 1：用 HBuilderX 但没运行 H5

**症状**：直接用浏览器打开 HTML 文件

**解决**：必须通过 HBuilderX 的"运行到浏览器"菜单启动

### 错误 2：manifest.json 配置不生效

**症状**：修改了 manifest.json 但代理不工作

**解决**：
1. 完全关闭 HBuilderX
2. 删除 `unpackage` 目录
3. 重新打开 HBuilderX
4. 重新运行到浏览器

### 错误 3：端口被占用

**症状**：启动时报错端口已被使用

**解决**：
```powershell
# 查找占用端口的进程
netstat -ano | findstr :8080

# 结束进程（替换 <PID> 为实际进程ID）
taskkill /PID <PID> /F
```

## 🎓 推荐做法

**最简单的方案**：使用方案 4（修改 CORS）

1. 修改 `backend/main.py` 添加 CORS 配置
2. 使用完整 URL：`http://localhost:8000/api/v1`
3. 重启后端
4. 刷新前端页面

这样最直接，不依赖代理！

## 📞 下一步

请尝试以下操作：

### 快速测试

**在浏览器控制台（F12 -> Console）运行**：

```javascript
// 测试 1：检查当前地址
console.log('当前地址:', window.location.href)

// 测试 2：手动发送请求测试代理
fetch('/api/v1/openings/stats')
  .then(r => r.json())
  .then(data => console.log('代理工作！数据:', data))
  .catch(e => console.error('代理失败:', e))

// 测试 3：直接请求后端
fetch('http://localhost:8000/api/v1/openings/stats')
  .then(r => r.json())
  .then(data => console.log('后端工作！数据:', data))
  .catch(e => console.error('后端失败或CORS问题:', e))
```

把这三个测试的结果告诉我，我就能准确判断问题所在！

