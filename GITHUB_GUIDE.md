# GitHub 使用指南

## 🚀 第一次上传到 GitHub

### 步骤 1：创建 GitHub 仓库

1. 登录 [GitHub](https://github.com)
2. 点击右上角 **+** → **New repository**
3. 填写信息：
   - Repository name: `ai-news-daily`
   - Description: `AI 资讯日报邮件助手 - 自动爬取AI资讯并发送邮件`
   - 选择 **Private**（私有）或 **Public**（公开）
   - ⚠️ **不要** 勾选 "Initialize this repository with a README"
4. 点击 **Create repository**

### 步骤 2：连接本地仓库到 GitHub

复制 GitHub 提供的命令，在终端运行：

```bash
# 方式1：使用 HTTPS（推荐新手）
git remote add origin https://github.com/YOUR_USERNAME/ai-news-daily.git

# 方式2：使用 SSH（需要配置 SSH key）
git remote add origin git@github.com:YOUR_USERNAME/ai-news-daily.git
```

将 `YOUR_USERNAME` 替换为您的 GitHub 用户名。

### 步骤 3：推送代码

```bash
# 推送到 GitHub
git push -u origin main

# 如果提示 main 分支不存在，使用：
git push -u origin master
```

## 📤 日常同步到 GitHub

### 方法 1：使用同步脚本（推荐）

```bash
# 直接运行同步脚本
./sync_github.sh

# 脚本会：
# 1. 自动检测更改
# 2. 询问提交信息
# 3. 提交并推送到 GitHub
```

### 方法 2：手动同步

```bash
# 1. 查看更改
git status

# 2. 添加所有更改
git add .

# 3. 提交更改
git commit -m "更新说明"

# 4. 推送到 GitHub
git push origin main
```

## 🔄 从 GitHub 拉取最新代码

```bash
# 拉取最新代码
git pull origin main

# 如果有冲突，需要手动解决
```

## 📝 版本管理最佳实践

### 提交信息格式

```bash
# 功能添加
git commit -m "feat: 添加新的爬虫源"

# 错误修复
git commit -m "fix: 修复邮件发送失败问题"

# 文档更新
git commit -m "docs: 更新部署文档"

# 性能优化
git commit -m "perf: 优化爬虫速度"

# 代码重构
git commit -m "refactor: 重构评分算法"
```

### 创建版本标签

```bash
# 创建版本标签
git tag -a v1.0.0 -m "第一个正式版本"

# 推送标签到 GitHub
git push origin v1.0.0

# 查看所有标签
git tag -l
```

## 🌟 GitHub 进阶功能

### 1. 创建 README 展示

GitHub 会自动显示 README.md，已经为您创建好了。

### 2. 添加 .gitignore

已经创建了 .gitignore 文件，自动忽略：
- `node_modules/` - 前端依赖
- `.env` - 敏感配置
- `*.db` - 数据库文件
- `__pycache__/` - Python 缓存

### 3. 保护敏感信息

⚠️ **重要**：永远不要提交以下内容：
- `.env` 文件（包含邮箱密码）
- 真实的邮箱授权码
- 其他密码或密钥

### 4. 协作开发

如果需要和他人协作：

```bash
# 克隆仓库
git clone https://github.com/YOUR_USERNAME/ai-news-daily.git

# 创建新分支
git checkout -b feature/new-feature

# 提交更改后推送分支
git push origin feature/new-feature

# 在 GitHub 上创建 Pull Request
```

## 🔧 常见问题

### 1. 推送失败：认证错误

如果使用 HTTPS，GitHub 需要 Personal Access Token：

1. GitHub → Settings → Developer settings
2. Personal access tokens → Tokens (classic)
3. Generate new token
4. 勾选 `repo` 权限
5. 使用 token 作为密码

### 2. 推送失败：仓库不存在

```bash
# 检查远程仓库配置
git remote -v

# 如果地址错误，重新设置
git remote set-url origin https://github.com/YOUR_USERNAME/ai-news-daily.git
```

### 3. 分支名称问题

GitHub 默认分支可能是 `main` 或 `master`：

```bash
# 查看当前分支
git branch

# 重命名分支
git branch -m master main

# 推送并设置上游
git push -u origin main
```

### 4. 大文件问题

如果文件超过 100MB，GitHub 会拒绝：

```bash
# 使用 Git LFS
git lfs track "*.db"
git add .gitattributes
```

## 💡 快速命令参考

```bash
# 初始化
git init                        # 初始化仓库
git remote add origin URL       # 添加远程仓库

# 日常操作
./sync_github.sh                # 使用同步脚本
git status                      # 查看状态
git add .                       # 添加所有更改
git commit -m "message"         # 提交
git push                        # 推送
git pull                        # 拉取

# 分支操作
git branch                      # 查看分支
git checkout -b new-branch      # 创建新分支
git merge branch-name           # 合并分支

# 版本管理
git tag v1.0.0                  # 创建标签
git push --tags                 # 推送标签

# 查看历史
git log --oneline               # 查看提交历史
git diff                        # 查看更改
```

## 📚 后续开发流程

当我为您开发新版本后：

1. **我会提醒您**：开发完成，准备同步
2. **您运行同步脚本**：`./sync_github.sh`
3. **输入版本说明**：如 "v1.1.0: 添加更多爬虫源"
4. **自动同步**：脚本会自动提交并推送

这样您的所有更新都会保存在 GitHub 上，随时可以查看历史版本或回滚。

---

💡 **提示**：建议将仓库设为私有（Private），保护您的邮箱配置信息安全。