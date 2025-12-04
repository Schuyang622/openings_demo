# uni-app 开发服务器重启说明

## ⚠️ 重要：必须重启开发服务器

修改了 `manifest.json` 和 `api/index.js` 后，**必须重启**才能生效！

## 🚀 重启步骤

### 使用 HBuilderX（推荐）

1. **停止当前服务**
   - 在 HBuilderX 底部的控制台中
   - 点击红色的停止按钮 ⬛

2. **重新运行**
   - 点击菜单：运行 -> 停止运行
   - 然后：运行 -> 运行到浏览器 -> Chrome

### 使用命令行

如果使用命令行启动的：

```powershell
# 在 app_frontend 目录
# 1. 停止当前服务（按 Ctrl+C）

# 2. 重新启动
npm run dev:h5
```

## ✅ 验证配置

### 1. 检查后端是否运行

打开浏览器访问：
```
http://localhost:8000/docs
```

应该看到 FastAPI 的 Swagger 文档页面。

### 2. 检查代理配置

重启前端后，打开浏览器开发者工具（F12）：

1. 进入 **Network（网络）** 标签页
2. 尝试登录（用户名: admin, 密码: admin123）
3. 查看请求：

**正确的请求**：
```
Request URL: http://localhost:8080/api/v1/auth/login
Status: 200 OK
```

**说明**：
- 请求地址是 `localhost:8080`（前端地址）
- 代理会自动转发到 `localhost:8000`（后端地址）

### 3. 控制台日志

如果看到类似错误：
```
Failed to connect to localhost/127.0.0.1:8000
```

说明**还没有重启**或**后端没运行**。

## 🔧 完整的启动顺序

### 第一步：启动后端

```powershell
cd backend
python main.py
```

应该看到：
```
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### 第二步：启动前端

**方式 A - HBuilderX**：
1. 打开 HBuilderX
2. 文件 -> 打开目录 -> 选择 `app_frontend`
3. 运行 -> 运行到浏览器 -> Chrome

**方式 B - 命令行**：
```powershell
cd app_frontend
npm install  # 首次运行需要
npm run dev:h5
```

### 第三步：访问应用

浏览器自动打开或手动访问：
```
http://localhost:8080
```

## 📝 配置说明

### manifest.json - 代理配置

```json
"h5": {
  "devServer": {
    "port": 8080,
    "proxy": {
      "/api": {
        "target": "http://localhost:8000",
        "changeOrigin": true,
        "pathRewrite": {
          "^/api": "/api"
        }
      }
    }
  }
}
```

### api/index.js - API 地址

```javascript
// 使用相对路径，由代理转发
const BASE_URL = '/api/v1'
```

## 🐛 故障排查

### 问题 1：还是报错 "Failed to connect"

**解决**：
1. 确认已经重启了前端服务
2. 确认后端正在运行（访问 http://localhost:8000/docs）
3. 清除浏览器缓存（Ctrl+Shift+Delete）
4. 硬刷新页面（Ctrl+F5）

### 问题 2：404 Not Found

**解决**：
检查 API 地址是否正确：
- 前端请求：`/api/v1/auth/login`
- 代理转发：`http://localhost:8000/api/v1/auth/login`

### 问题 3：CORS 错误

**解决**：
使用代理后不应该有 CORS 错误。如果还有，检查：
1. 是否使用了相对路径 `/api/v1`
2. 是否重启了开发服务器

## ✨ 测试登录

重启后，在移动端页面：

1. 点击右上角的 **+** 按钮
2. 会跳转到登录页
3. 输入：
   - 用户名：`admin`
   - 密码：`admin123`
4. 点击 **Sign In**
5. 应该能成功登录并跳转到发布页面

## 📞 需要帮助？

如果还是不行，请提供：
1. 浏览器控制台的完整错误信息（F12 -> Console）
2. Network 标签页中失败请求的详细信息
3. 后端控制台的输出

---

**记住**：修改 manifest.json 后，一定要重启！🔄

