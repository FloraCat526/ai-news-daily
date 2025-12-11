#!/bin/bash

echo "AI 资讯日报助手启动器"
echo "===================="

if [ ! -f ".env" ]; then
    echo ""
    echo "⚠️  未找到 .env 文件，正在创建..."
    echo ""
    echo "请输入 QQ 邮箱:"
    read -r qq_email
    echo ""
    echo "请输入 QQ 邮箱授权码 (在QQ邮箱设置中获取):"
    read -r qq_auth_code

    cat > .env << EOF
QQ_EMAIL=$qq_email
QQ_AUTH_CODE=$qq_auth_code
DATABASE_URL=sqlite:///./news.db
EOF
    echo "✅ .env 文件已创建"
fi

source .env

if [ ! -d "venv" ]; then
    echo ""
    echo "📦 正在创建 Python 虚拟环境..."
    python3 -m venv venv
    source venv/bin/activate
    pip install -q -r backend/requirements.txt
    echo "✅ Python 依赖安装完成"
else
    source venv/bin/activate
fi

if [ ! -d "frontend/node_modules" ]; then
    echo ""
    echo "📦 正在安装前端依赖..."
    cd frontend
    npm install --silent
    cd ..
    echo "✅ 前端依赖安装完成"
fi

echo ""
echo "🏗️  正在构建前端..."
cd frontend
npm run build --silent
cd ..
echo "✅ 前端构建完成"

echo ""
echo "🚀 启动服务器..."
echo ""
echo "==========================================="
echo "🌐 访问地址: http://localhost:8000"
echo "📧 配置的邮箱: $QQ_EMAIL"
echo "⏰ 每天北京时间 7:00 自动发送日报"
echo "==========================================="
echo ""

export PYTHONPATH="${PYTHONPATH}:backend"
cd backend && python3 -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload