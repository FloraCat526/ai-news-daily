#!/bin/bash

echo "🚀 AI 资讯日报 - 部署助手"
echo "========================="
echo ""

# 检查是否安装了 Railway CLI
if ! command -v railway &> /dev/null; then
    echo "📦 Railway CLI 未安装，正在安装..."
    echo ""

    if [[ "$OSTYPE" == "darwin"* ]]; then
        # macOS
        brew install railway
    else
        # Linux/其他
        npm i -g @railway/cli
    fi

    echo "✅ Railway CLI 安装完成"
    echo ""
fi

# 确保所有更改已提交
if [ -n "$(git status --porcelain)" ]; then
    echo "⚠️  检测到未提交的更改"
    echo ""
    echo "是否要先提交更改？(y/n)"
    read -r answer

    if [ "$answer" = "y" ]; then
        git add .
        echo "请输入提交信息："
        read -r commit_msg
        git commit -m "${commit_msg:-'Deploy update'}"
        echo "✅ 更改已提交"
    fi
fi

echo ""
echo "请选择部署方式："
echo "1) 首次部署（创建新项目）"
echo "2) 更新部署（已有项目）"
echo "3) 查看部署状态"
echo ""
read -p "请选择 (1/2/3): " choice

case $choice in
    1)
        echo ""
        echo "🆕 创建新的 Railway 项目..."
        echo ""

        # 登录 Railway
        echo "📱 请在浏览器中登录 Railway..."
        railway login

        # 初始化项目
        echo ""
        echo "🏗️  初始化 Railway 项目..."
        railway init

        # 设置环境变量
        echo ""
        echo "⚙️  配置环境变量..."
        echo ""
        echo "请输入您的 QQ 邮箱："
        read -r qq_email
        echo "请输入 QQ 邮箱授权码："
        read -s qq_auth_code
        echo ""

        railway variables set QQ_EMAIL="$qq_email"
        railway variables set QQ_AUTH_CODE="$qq_auth_code"
        railway variables set DATABASE_URL="sqlite:///./news.db"

        echo "✅ 环境变量配置完成"

        # 部署
        echo ""
        echo "🚀 开始部署..."
        railway up --detach

        echo ""
        echo "✅ 部署已启动！"
        echo ""
        echo "📋 后续步骤："
        echo "1. 运行 'railway domain' 生成公网域名"
        echo "2. 访问 https://railway.app/dashboard 查看部署状态"
        echo "3. 查看日志：railway logs"
        ;;

    2)
        echo ""
        echo "🔄 更新部署..."

        # 确保登录
        railway login

        # 部署更新
        railway up --detach

        echo ""
        echo "✅ 更新已推送！"
        echo "运行 'railway logs' 查看部署日志"
        ;;

    3)
        echo ""
        echo "📊 查看部署状态..."
        echo ""

        # 显示项目信息
        railway status

        echo ""
        echo "📝 查看最近日志..."
        railway logs --lines 20
        ;;

    *)
        echo "无效选择"
        ;;
esac

echo ""
echo "💡 提示："
echo "- 查看日志：railway logs"
echo "- 查看状态：railway status"
echo "- 生成域名：railway domain"
echo "- 打开控制台：railway open"