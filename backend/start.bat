@echo off
REM ============================================
REM Openings Platform 启动脚本 (Windows)
REM 用途：快速启动后端服务
REM ============================================

echo 🚀 启动 Openings Platform 后端服务...

REM 检查Python环境
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python 未安装，请先安装 Python 3.9+
    exit /b 1
)

REM 检查虚拟环境
if not exist "venv" (
    echo 📦 创建虚拟环境...
    python -m venv venv
)

REM 激活虚拟环境
echo 🔧 激活虚拟环境...
call venv\Scripts\activate.bat

REM 安装依赖
echo 📥 安装依赖包...
pip install -r requirements.txt

REM 检查环境变量文件
if not exist ".env" (
    echo ⚠️  未找到 .env 文件，从示例复制...
    copy .env.example .env
    echo ⚠️  请编辑 .env 文件配置数据库连接信息
    exit /b 1
)

REM 创建必要的目录
if not exist "logs" mkdir logs
if not exist "uploads" mkdir uploads

REM 启动服务
echo ✅ 启动服务...
python main.py

