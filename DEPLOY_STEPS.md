# 🚀 部署上线详细步骤

## 方案一：Railway 部署（推荐）✨

### 为什么选择 Railway？
- ✅ **免费额度**：每月 $5 免费额度，足够个人使用
- ✅ **一键部署**：支持 Docker，自动构建
- ✅ **自带数据库**：SQLite 数据持久化
- ✅ **自动 HTTPS**：免费 SSL 证书
- ✅ **定时任务**：应用内定时器正常工作

### 📋 部署步骤

#### 步骤 1：准备 GitHub 仓库

```bash
# 确保代码已推送到 GitHub
git add .
git commit -m "准备部署"
git push origin main
```

#### 步骤 2：注册 Railway

1. 访问 [Railway.app](https://railway.app)
2. 点击 **Login with GitHub**
3. 授权 Railway 访问您的 GitHub

#### 步骤 3：创建项目

**方式 A：通过 Web 界面（新手推荐）**

1. 登录 [Railway Dashboard](https://railway.app/dashboard)
2. 点击 **New Project**
3. 选择 **Deploy from GitHub repo**
4. 搜索并选择 `ai-news-daily`
5. Railway 会自动检测 Dockerfile 并开始构建

**方式 B：使用命令行工具**

```bash
# 运行部署脚本
./deploy.sh

# 选择 1 - 首次部署
# 按提示操作即可
```

#### 步骤 4：配置环境变量

在 Railway Dashboard 中：

1. 点击您的项目
2. 进入 **Variables** 标签
3. 添加以下环境变量：

```
QQ_EMAIL=您的QQ邮箱@qq.com
QQ_AUTH_CODE=您的QQ邮箱授权码
DATABASE_URL=sqlite:///./news.db
TZ=Asia/Shanghai
```

点击 **Add** 保存每个变量。

#### 步骤 5：生成公网访问地址

1. 在项目页面，点击 **Settings**
2. 找到 **Domains** 部分
3. 点击 **Generate Domain**
4. Railway 会生成一个类似 `ai-news-daily-production.up.railway.app` 的域名

#### 步骤 6：验证部署

1. 访问生成的域名
2. 测试功能：
   - 点击"立即爬取"测试爬虫
   - 配置邮箱设置
   - 点击"发送邮件"测试邮件功能

### 🔧 部署后配置

#### 查看日志

```bash
# 命令行查看
railway logs

# 或在 Dashboard 点击 View Logs
```

#### 重启应用

```bash
# 命令行重启
railway restart

# 或在 Dashboard 点击 Restart
```

#### 更新部署

```bash
# 修改代码后
git add .
git commit -m "更新功能"
git push origin main

# Railway 会自动重新部署
```

## 方案二：Render 部署（备选）

### 部署步骤

1. 访问 [Render.com](https://render.com)
2. 注册并连接 GitHub
3. New → Web Service
4. 选择您的仓库
5. 配置：
   - Name: `ai-news-daily`
   - Environment: `Docker`
   - Plan: `Free`
6. 添加环境变量
7. 点击 Create Web Service

### 注意事项
- Render 免费层会在 15 分钟无活动后休眠
- 首次访问可能需要等待 30 秒启动

## 方案三：VPS 部署（进阶）

如果您有自己的服务器：

### 1. 准备服务器
```bash
# 更新系统
sudo apt update && sudo apt upgrade -y

# 安装 Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh

# 安装 Docker Compose
sudo apt install docker-compose -y
```

### 2. 克隆项目
```bash
git clone https://github.com/YOUR_USERNAME/ai-news-daily.git
cd ai-news-daily
```

### 3. 配置环境变量
```bash
cp backend/.env.example .env
nano .env  # 编辑配置
```

### 4. 启动服务
```bash
# 使用 Docker Compose
docker-compose up -d

# 或使用 Docker
docker build -t ai-news-daily .
docker run -d \
  -p 80:8000 \
  -e QQ_EMAIL=your@qq.com \
  -e QQ_AUTH_CODE=your-code \
  --name ai-news-daily \
  ai-news-daily
```

### 5. 配置 Nginx（可选）
```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

## 🎯 部署检查清单

### 部署前
- [ ] 代码已推送到 GitHub
- [ ] 获取了 QQ 邮箱授权码
- [ ] 测试了本地运行

### 部署中
- [ ] 选择部署平台（Railway/Render/VPS）
- [ ] 配置环境变量
- [ ] 生成公网访问地址

### 部署后
- [ ] 访问网站测试
- [ ] 测试爬虫功能
- [ ] 测试邮件发送
- [ ] 确认定时任务（第二天早上 7 点）

## 📊 监控和维护

### 日常监控
- 每天检查是否收到日报邮件
- 每周查看一次 Railway Dashboard
- 关注免费额度使用情况

### 故障处理

#### 网站无法访问
1. 检查 Railway 项目状态
2. 查看部署日志
3. 确认域名设置

#### 邮件发送失败
1. 检查环境变量配置
2. 确认 QQ 邮箱授权码有效
3. 查看错误日志

#### 爬虫无数据
1. 检查网络连接
2. 查看爬虫日志
3. 部分源可能暂时不可用

## 💰 费用说明

### Railway
- **免费额度**：$5/月
- **包含**：500 小时运行时间
- **足够**：24/7 运行一个小应用

### Render
- **免费层**：永久免费
- **限制**：15 分钟无活动后休眠
- **适合**：低频使用

### VPS（如需购买）
- **最低配置**：1核1G内存
- **推荐**：Vultr ($5/月) 或 DigitalOcean ($5/月)

## 🆘 需要帮助？

如果遇到问题：

1. **查看日志**：`railway logs` 或 Dashboard
2. **检查环境变量**：确保 QQ_EMAIL 和 QQ_AUTH_CODE 正确
3. **重启应用**：`railway restart`
4. **查看文档**：[Railway 文档](https://docs.railway.app)

---

### 🎉 推荐操作流程

1. **现在立即执行**：
   ```bash
   ./deploy.sh
   ```

2. **选择** "1) 首次部署"

3. **按提示操作**，5 分钟内完成部署！

部署成功后，您将拥有一个 24/7 运行的 AI 资讯日报系统！