#!/bin/bash

# GitHub 同步脚本
# 用于快速提交和推送代码到 GitHub

echo "🚀 GitHub 同步工具"
echo "=================="

# 检查是否有未提交的更改
if [ -z "$(git status --porcelain)" ]; then
    echo "✅ 没有需要提交的更改"
    echo ""
    echo "正在拉取远程更新..."
    git pull origin main
    echo "✅ 同步完成！"
    exit 0
fi

# 显示当前状态
echo ""
echo "📋 当前更改："
git status --short
echo ""

# 询问提交信息
echo "请输入本次更新的描述（直接回车使用默认信息）："
read -r commit_message

# 如果没有输入，使用默认信息
if [ -z "$commit_message" ]; then
    commit_message="Update: $(date '+%Y-%m-%d %H:%M:%S')"
fi

# 添加所有更改
echo ""
echo "📦 添加所有更改..."
git add .

# 提交更改
echo "💾 提交更改..."
git commit -m "$commit_message"

# 检查是否已经配置远程仓库
if git remote | grep -q "origin"; then
    # 推送到远程仓库
    echo ""
    echo "⬆️  推送到 GitHub..."
    git push origin main

    if [ $? -eq 0 ]; then
        echo ""
        echo "✅ 成功同步到 GitHub！"
        echo ""
        echo "查看仓库: $(git remote get-url origin | sed 's/\.git$//')"
    else
        echo ""
        echo "⚠️  推送失败，可能需要先拉取远程更改："
        echo "   git pull origin main"
        echo "   然后重新运行此脚本"
    fi
else
    echo ""
    echo "⚠️  还没有配置 GitHub 远程仓库"
    echo ""
    echo "请先在 GitHub 创建仓库，然后运行："
    echo "   git remote add origin https://github.com/YOUR_USERNAME/ai-news-daily.git"
    echo ""
    echo "或使用 SSH："
    echo "   git remote add origin git@github.com:YOUR_USERNAME/ai-news-daily.git"
fi