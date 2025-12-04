# 静态资源说明

## 📁 目录结构

```
static/
├── tab-home.png          # 底部导航 - 首页默认图标
├── tab-home-active.png   # 底部导航 - 首页激活图标
├── logo.png              # 应用图标
└── ...                   # 其他静态资源
```

## 🎨 图标要求

### 底部导航图标
- **尺寸**: 81px × 81px (推荐)
- **格式**: PNG (支持透明)
- **颜色**: 
  - 默认状态: 灰色 (#999999)
  - 激活状态: 蓝色 (#2563eb)

### 应用图标
- **尺寸**: 1024px × 1024px
- **格式**: PNG
- **用途**: App 图标、启动页

## 📦 图标生成工具

推荐使用以下工具生成图标：

1. **IconFont**: https://www.iconfont.cn/
2. **Flaticon**: https://www.flaticon.com/
3. **Icons8**: https://icons8.com/

## 💡 占位符说明

当前项目使用 emoji 作为临时图标：
- 🏢 公司图标
- 📍 位置图标
- ⏰ 时间图标
- 👁️ 浏览图标
- 🔗 点击图标

正式发布前需要替换为实际图标文件。

## 🔧 如何添加图标

### 方式一：使用图片文件

1. 将图标文件放到 `static/` 目录
2. 在代码中引用：

```vue
<image src="/static/icon-name.png" />
```

### 方式二：使用 IconFont

1. 在 IconFont 生成字体文件
2. 放到 `static/fonts/` 目录
3. 在 CSS 中引用：

```scss
@font-face {
  font-family: 'iconfont';
  src: url('/static/fonts/iconfont.ttf');
}

.icon {
  font-family: 'iconfont';
}
```

### 方式三：使用 uni-icons

```vue
<uni-icons type="home" size="20" />
```

安装：
```bash
npm install @dcloudio/uni-ui
```

## 📝 注意事项

1. **图片大小**: 建议单张图片不超过 100KB
2. **命名规范**: 使用小写字母和连字符，如 `icon-home.png`
3. **路径引用**: 静态资源使用绝对路径 `/static/...`
4. **平台差异**: 小程序对图片大小有限制（单包不超过 2MB）

