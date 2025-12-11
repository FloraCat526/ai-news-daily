# 🚀 使用 Render 免费部署（推荐）

## 为什么选择 Render？
- ✅ **完全免费**：个人项目永久免费
- ✅ **无需信用卡**：注册即可使用
- ✅ **自动部署**：连接 GitHub 自动部署
- ✅ **免费 SSL**：自带 HTTPS
- ✅ **亚洲节点**：支持新加坡区域，国内访问快

## 📋 部署步骤（5分钟完成）

### 步骤 1：推送代码到 GitHub

```bash
# 使用同步脚本
./sync_github.sh
```

### 步骤 2：注册 Render

1. 访问 [Render.com](https://render.com)
2. 点击 **Get Started for Free**
3. 选择 **Sign up with GitHub**
4. 授权 Render 访问您的 GitHub

### 步骤 3：创建 Web Service

1. 登录后点击 **New +** → **Web Service**

2. 连接 GitHub 仓库：
   - 点击 **Connect a GitHub repository**
   - 搜索并选择 `ai-news-daily`
   - 点击 **Connect**

3. 配置服务：
   - **Name**: `ai-news-daily`（或任意名称）
   - **Region**: `Singapore (Southeast Asia)` （亚洲，访问快）
   - **Branch**: `main`
   - **Runtime**: `Docker`（会自动检测）
   - **Instance Type**: 选择 **Free** ($0/month)

### 步骤 4：添加环境变量

滚动到 **Environment Variables** 部分，点击 **Add Environment Variable**：

| Key | Value |
|-----|-------|
| QQ_EMAIL | 您的QQ邮箱@qq.com |
| QQ_AUTH_CODE | 您的QQ邮箱授权码 |
| DATABASE_URL | sqlite:///./news.db |
| TZ | Asia/Shanghai |

### 步骤 5：创建服务

1. 点击页面底部的 **Create Web Service**
2. Render 开始自动构建和部署（约 3-5 分钟）
3. 构建完成后，会显示绿色的 **Live** 状态

### 步骤 6：获取访问地址

部署成功后，您会得到一个地址：
```
https://ai-news-daily-xxxx.onrender.com
```

点击即可访问您的应用！

## ⚠️ Render 免费版注意事项

### 1. 冷启动
- 免费版在 **15分钟无访问** 后会休眠
- 再次访问时需要 **30秒左右** 启动
- 解决方案：使用免费的监控服务定时访问

### 2. 数据持久化
- 免费版每次部署会重置数据
- 建议：重要数据定期备份

### 3. 定时任务
- 应用内的定时任务正常工作
- 但如果应用休眠，定时任务会暂停
- 解决方案见下文

## 🔧 保持应用活跃（可选）

### 方法 1：使用 UptimeRobot（推荐）

1. 注册 [UptimeRobot](https://uptimerobot.com)（免费）
2. 添加监控：
   - Monitor Type: `HTTP(s)`
   - URL: `https://your-app.onrender.com/api/status`
   - Monitoring Interval: `5 minutes`
3. 这样应用会保持活跃状态

### 方法 2：使用 GitHub Actions

创建 `.github/workflows/keep-alive.yml`：

```yaml
name: Keep Alive

on:
  schedule:
    - cron: '*/10 * * * *'  # 每10分钟运行一次

jobs:
  ping:
    runs-on: ubuntu-latest
    steps:
      - name: Ping application
        run: |
          curl https://your-app.onrender.com/api/status
```

## 📊 部署后测试

1. **访问首页**：检查页面是否正常加载
2. **测试爬虫**：
   ```bash
   curl -X POST https://your-app.onrender.com/api/crawl
   ```
3. **测试邮件**：在设置页面配置后发送测试邮件

## 🔄 更新部署

当您更新代码后：

```bash
# 提交并推送到 GitHub
git add .
git commit -m "更新功能"
git push origin main

# Render 会自动重新部署（约2-3分钟）
```

## 🎯 快速开始

**现在就部署：**

1. 确保代码已推送到 GitHub：
   ```bash
   ./sync_github.sh
   ```

2. 访问 [Render.com](https://render.com) 开始部署

3. 5分钟后即可使用！

## 🆘 故障排除

### 部署失败
- 查看 Logs 标签中的错误信息
- 确认 Dockerfile 存在
- 检查 GitHub 仓库是否公开或已授权

### 无法发送邮件
- 确认环境变量 QQ_EMAIL 和 QQ_AUTH_CODE 正确
- 检查 QQ 邮箱 SMTP 服务已开启

### 应用访问慢
- 首次访问需要冷启动（30秒）
- 使用 UptimeRobot 保持活跃

---

## 🎉 立即行动

1. **现在访问** → [Render.com](https://render.com)
2. **5分钟完成部署**
3. **完全免费使用**

需要帮助随时问我！