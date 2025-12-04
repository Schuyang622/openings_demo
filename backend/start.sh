#!/bin/bash

# ============================================
# Openings Platform 启动脚本
# 用途：快速启动后端服务
# ============================================

echo "🚀 启动 Openings Platform 后端服务..."

# 检查Python环境
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 未安装，请先安装 Python 3.9+"
    exit 1
fi

# 检查虚拟环境
if [ ! -d "venv" ]; then
    echo "📦 创建虚拟环境..."
    python3 -m venv venv
fi

# 激活虚拟环境
echo "🔧 激活虚拟环境..."
source venv/bin/activate

# 安装依赖
echo "📥 安装依赖包..."
pip install -r requirements.txt

# 检查环境变量文件
if [ ! -f ".env" ]; then
    echo "⚠️  未找到 .env 文件，从示例复制..."
    cp .env.example .env
    echo "⚠️  请编辑 .env 文件配置数据库连接信息"
    exit 1
fi

# 创建必要的目录
mkdir -p logs uploads

# 启动服务
echo "✅ 启动服务..."
python main.py

