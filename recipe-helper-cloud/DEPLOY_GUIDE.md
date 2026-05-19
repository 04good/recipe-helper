# 🚀 菜谱助手 - 云端部署完整指南

> 0 基础也能跟着做，全程免费，预计 1 小时内搞定

## 📦 你拿到的文件结构

```
recipe-helper-cloud/
├── backend/                    ← 部署到 Render（云服务器）
│   ├── app.py
│   ├── requirements.txt
│   └── Procfile
│
└── frontend/                   ← 部署到 Vercel（静态网站）
    ├── index.html
    ├── manifest.json           ← PWA 配置（让网页变 App）
    ├── sw.js                   ← Service Worker（离线支持）
    ├── icon-192.png            ← App 图标（小）
    ├── icon-512.png            ← App 图标（大）
    └── vercel.json             ← Vercel 配置
```

---

## 🎯 部署 4 步走

### 第 1 步：准备 GitHub 账号（10 分钟）

Render 和 Vercel 都要求代码放在 GitHub。

1. 注册 GitHub：https://github.com/signup
2. 创建一个**新仓库**（New repository）：
   - 名字随便起，比如 `recipe-helper`
   - 选 Public（公开）
3. **上传项目文件**：
   - 简单做法：直接在网页上点 "uploading an existing file"，把整个 `recipe-helper-cloud` 文件夹拖进去
   - 进阶做法：用 Git 命令行（适合后续频繁修改）

> 💡 不会用 Git 没关系，网页拖拽完全够用！

---

### 第 2 步：部署后端到 Render（15 分钟）

**Render 是什么？** 一个免费的云服务器平台，专门跑 Python/Node 这类后端代码。

1. 打开 https://render.com，用 GitHub 账号登录
2. 点 **"New +"** → **"Web Service"**
3. 连接你刚才创建的 GitHub 仓库
4. 填写配置：

   | 配置项 | 填什么 |
   |--------|--------|
   | **Name** | `recipe-helper-api`（随便起） |
   | **Root Directory** | `backend` ⚠️ 重要 |
   | **Environment** | Python 3 |
   | **Build Command** | `pip install -r requirements.txt` |
   | **Start Command** | `gunicorn app:app` |
   | **Instance Type** | Free（免费版） |

5. **关键步骤：设置环境变量**
   - 往下滑找到 **"Environment Variables"**
   - 点 "Add Environment Variable"
   - Key: `DEEPSEEK_API_KEY`
   - Value: 你从 DeepSeek 复制的 API Key
   - 这样 Key 就不会泄露到代码里

6. 点 **"Create Web Service"**，等它部署（约 3-5 分钟）

7. 部署完成后，**复制你的后端网址**，长这样：
   ```
   https://recipe-helper-api-xxxx.onrender.com
   ```
   打开这个网址，看到 `{"status":"ok","message":"🍳 菜谱助手后端运行中"}` 就说明成功了！

> ⚠️ **免费版限制**：15 分钟没人访问会"睡觉"，第一次访问要等 30 秒唤醒。完全够个人用。

---

### 第 3 步：修改前端配置（2 分钟）

打开 `frontend/index.html`，找到这一行：

```javascript
const API_BASE = 'https://你的后端地址.onrender.com';
```

把它换成你**第 2 步拿到的真实后端地址**，保存。

**重要：把修改后的 index.html 重新上传到 GitHub**（覆盖原文件）

---

### 第 4 步：部署前端到 Vercel（10 分钟）

**Vercel 是什么？** 全球最快的静态网站托管平台，免费且超简单。

1. 打开 https://vercel.com，用 GitHub 账号登录
2. 点 **"Add New"** → **"Project"**
3. 选择刚才那个 GitHub 仓库，点 **"Import"**
4. 填写配置：

   | 配置项 | 填什么 |
   |--------|--------|
   | **Root Directory** | `frontend` ⚠️ 点 "Edit" 改成 frontend |
   | **Framework Preset** | Other |
   | 其他全部默认 | |

5. 点 **"Deploy"**，等 1 分钟

6. 部署完成！**你会得到一个网址**，比如：
   ```
   https://recipe-helper.vercel.app
   ```

7. 用手机打开这个网址，**完成！** 🎉

---

## 📱 把它变成手机 App（重头戏！）

### iPhone：
1. Safari 打开你的 Vercel 网址
2. 点底部分享按钮 → "添加到主屏幕"
3. 桌面上多了一个 App 图标，点开跟原生 App 一样

### Android：
1. Chrome 打开网址
2. 网页顶部会自动弹"安装"提示，或点右上角菜单 → "添加到主屏幕"
3. 桌面有图标了

### 分享给朋友：
- 直接发网址，对方打开就能用
- 或者用网址生成器做个二维码，更方便

---

## 🔧 后续维护

### 想改代码怎么办？
- 改完之后**上传到 GitHub**（覆盖原文件）
- Render 和 Vercel 会**自动检测到更新并重新部署**
- 大约 1-2 分钟后，你的网址就是新版本了

### 想看后端日志（调试用）？
- Render 面板里 → 你的服务 → "Logs" 标签

### 余额提醒
- DeepSeek：充 10 块够用很久，余额可以在 https://platform.deepseek.com 看
- Render：完全免费（750 小时/月，单人用够够的）
- Vercel：完全免费（100GB 流量/月）

---

## 🆘 常见问题

**Q：后端部署失败？**
- 检查 Root Directory 是不是写了 `backend`
- 检查 Build/Start 命令有没有拼错
- 看 Logs 报错信息，发给我帮你看

**Q：前端能打开但生成菜谱失败？**
- 99% 是 `API_BASE` 没改对，检查 index.html 里的后端地址
- 打开 F12 控制台看红色报错

**Q：首次访问超慢？**
- 正常现象，Render 免费版的特点。后端"睡着"了，需要 30 秒唤醒
- 进阶方案：用 cron-job.org 每 10 分钟 ping 一次后端，让它一直醒着

**Q：朋友说打不开？**
- 检查 Vercel 部署有没有成功（面板里有绿色的 Ready 标志）
- 让朋友试试用 4G/5G 而不是 Wi-Fi（极少数公司网络会拦截）

---

## 🎁 部署完之后还能做什么？

- 🌐 **绑定自己的域名**：买个 `xxx.com`，在 Vercel 一键绑定
- 🔐 **加密码保护**：让只有特定人能用
- 📊 **加访问统计**：Vercel Analytics 免费
- 💾 **加历史记录**：用 Supabase 免费数据库存菜谱历史
- 🖼️ **加菜品图片**：调通义万相 API 生成菜品图

需要哪个就告诉我，我接着帮你做！
