# PC 端代理问题诊断和解决

## 🔍 当前配置检查

### PC 前端配置 ✅
- **vite.config.js**: 代理配置正确
  ```javascript
  proxy: {
    '/api': {
      target: 'http://127.0.0.1:8000',
      changeOrigin: true
    }
  }
  ```

- **api/index.js**: API 地址正确
  ```javascript
  baseURL: '/api/v1'
  ```

### 后端配置
- 监听地址：`0.0.0.0:8000`（允许所有IP访问）
- CORS配置：包含 `http://localhost:5173`

## 🐛 可能的问题

### 问题 1：Vite 开发服务器没有重启

**症状**：修改了 vite.config.js 但代理不生效

**解决**：
```powershell
# 在 pc_frontend 目录
# 停止开发服务器（Ctrl+C）
npm run dev
```

⚠️ **重要**：修改 `vite.config.js` 后必须重启！

### 问题 2：后端没有正确启动

**验证**：
```powershell
# 测试后端是否可访问
curl http://localhost:8000/health
# 或浏览器访问
http://localhost:8000/docs
```

应该能看到 Swagger 文档。

### 问题 3：代理路径配置问题

当前配置会将：
```
http://localhost:5173/api/v1/auth/login
```
代理转发为：
```
http://127.0.0.1:8000/api/v1/auth/login
```

这是正确的！

## ✅ 完整解决步骤

### 步骤 1：确认后端运行

```powershell
# 终端 1
cd backend
python main.py
```

应该看到：
```
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### 步骤 2：重启 PC 前端

```powershell
# 终端 2
cd pc_frontend

# 停止当前服务（Ctrl+C）
# 然后重新启动
npm run dev
```

应该看到：
```
VITE v5.x.x  ready in xxx ms

➜  Local:   http://localhost:5173/
➜  Network: use --host to expose
➜  press h + enter to show help
```

### 步骤 3：清除浏览器缓存

1. 打开浏览器 http://localhost:5173
2. 按 `Ctrl+Shift+Delete`
3. 清除缓存
4. 或直接按 `Ctrl+F5` 硬刷新

### 步骤 4：验证代理工作

打开浏览器开发者工具（F12）：

1. **Console 标签**测试：
   ```javascript
   // 测试代理是否工作
   fetch('/api/v1/openings/stats')
     .then(r => r.json())
     .then(data => console.log('✅ 代理工作！', data))
     .catch(e => console.error('❌ 代理失败：', e))
   ```

2. **Network 标签**查看：
   - 尝试登录
   - 查看请求 URL 应该是：`http://localhost:5173/api/v1/auth/login`
   - 状态应该是：`200 OK`

## 🔧 高级诊断

如果上述步骤都完成了还是不行，运行以下测试：

### 测试 1：直接访问后端

```javascript
// 在浏览器 Console 中
fetch('http://localhost:8000/api/v1/openings/stats')
  .then(r => r.json())
  .then(data => console.log('后端直接访问：', data))
  .catch(e => console.error('后端访问失败：', e))
```

### 测试 2：检查代理日志

Vite 开发服务器会在控制台显示代理日志。如果看到代理请求，但返回错误，会显示详细信息。

### 测试 3：尝试完整 URL（临时）

临时修改 `pc_frontend/src/api/index.js`：

```javascript
// 临时测试
const api = axios.create({
  baseURL: 'http://localhost:8000/api/v1',  // 完整 URL
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json'
  }
})
```

如果这样能工作，说明是代理配置问题。

## 🎯 推荐的完整配置

### vite.config.js（推荐配置）

```javascript
import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'
import path from 'path'

export default defineConfig({
  plugins: [vue()],
  resolve: {
    alias: {
      '@': path.resolve(__dirname, './src')
    }
  },
  server: {
    port: 5173,
    proxy: {
      '/api': {
        target: 'http://localhost:8000',  // 或 http://127.0.0.1:8000
        changeOrigin: true,
        secure: false,
        // 调试用：显示代理日志
        configure: (proxy, options) => {
          proxy.on('error', (err, req, res) => {
            console.log('proxy error', err);
          });
          proxy.on('proxyReq', (proxyReq, req, res) => {
            console.log('Sending Request:', req.method, req.url);
          });
          proxy.on('proxyRes', (proxyRes, req, res) => {
            console.log('Received Response:', proxyRes.statusCode, req.url);
          });
        }
      }
    }
  }
})
```

## 📋 检查清单

逐一检查：

- [ ] 后端正在运行（访问 http://localhost:8000/docs）
- [ ] 前端开发服务器已重启
- [ ] 浏览器缓存已清除
- [ ] F12 -> Network 中能看到请求
- [ ] 请求 URL 是 localhost:5173 而不是 localhost:8000
- [ ] 没有 CORS 错误（因为使用了代理）
- [ ] Console 中没有其他 JavaScript 错误

## 💡 常见错误信息

### 错误 1: `net::ERR_CONNECTION_REFUSED`
**原因**：后端没运行
**解决**：启动后端 `python main.py`

### 错误 2: `404 Not Found`
**原因**：API 路径不对
**解决**：检查路径是否正确（/api/v1/...）

### 错误 3: `CORS policy error`
**原因**：没走代理，直接访问了后端
**解决**：确认 API baseURL 是相对路径 `/api/v1`

### 错误 4: `502 Bad Gateway`
**原因**：代理配置的 target 地址错误
**解决**：确认后端确实在 localhost:8000

## 🆘 如果还是不行

提供以下信息：

1. **浏览器 Console 的完整错误信息**
2. **Network 标签中失败请求的详细信息**
   - Request URL
   - Status Code
   - Response
3. **前端终端的输出**（Vite 日志）
4. **后端终端的输出**（是否收到请求）

---

**快速修复命令**：
```powershell
# 终端 1
cd backend
python main.py

# 终端 2  
cd pc_frontend
# Ctrl+C 停止
npm run dev
```

然后浏览器 `Ctrl+F5` 硬刷新！

