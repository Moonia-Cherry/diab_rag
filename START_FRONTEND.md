# 🚀 前端快速开始

欢迎使用**医学 FAQ 知识库**的全新前端！

## ⚡ 30 秒快速开始

### Windows 用户

```bash
# 双击运行此文件
start_frontend.bat
```

或在 PowerShell 中运行：
```powershell
.\start_frontend.bat
```

### Mac/Linux 用户

```bash
# 给脚本执行权限
chmod +x start_frontend.sh

# 运行脚本
./start_frontend.sh
```

## 📱 访问前端

启动脚本运行后，在浏览器打开：

### 🌐 前端页面
```
http://localhost:8000
```

### 📚 API 文档
```
http://localhost:8000/docs
```

## ✨ 前端特性

### 🎨 现代化 UI
- 深色渐变背景
- 响应式设计
- 流畅的交互动画

### 💬 智能提问
- 输入任何医学问题
- 系统自动搜索最相关的 FAQ
- 显示详细答案和通俗解释

### 📊 系统信息
- 实时显示 API 连接状态
- 知识库统计信息
- 模型配置信息

### 🎯 搜索结果
- 按相关度排序
- 展示匹配度百分比
- 显示详细答案和简化版本

## 📖 使用示例

### 示例 1: 低血糖症状
```
询问: "血糖低了怎么办？"
结果: 显示 3 个最相关的 FAQ，带有详细的处理方法
```

### 示例 2: 饮食建议
```
询问: "糖尿病患者能吃什么？"
结果: 显示饮食指南和推荐食物
```

### 示例 3: 症状识别
```
询问: "这些症状是糖尿病吗？"
结果: 显示糖尿病的典型症状描述
```

## 🆘 常见问题

### Q: 启动时提示"找不到模块"
**A**: 请确保已安装所有依赖：
```bash
pip install -r requirements.txt
```

### Q: 前端无法连接到 API
**A**: 请确保：
1. API 服务已启动 (应显示 "Uvicorn running on http://127.0.0.1:8000")
2. 在同一台机器上或网络连接正常
3. 防火墙未阻止 8000 端口

### Q: 搜索返回"未找到相关结果"
**A**: 可能原因：
1. FAQ 数据库未构建（脚本会自动处理）
2. 问题表述太具体或太模糊
3. 尝试用不同的问题重新搜索

## 🎯 使用技巧

### 提升搜索精度

**不好的表述**:
- "糖?" 
- "感觉不好"
- "吃什么"

**好的表述**:
- "血糖低了怎么办？"
- "糖尿病患者的头晕症状"
- "糖尿病患者应该吃什么食物"

### 理解搜索结果的匹配度

| 匹配度 | 含义 | 建议 |
|--------|------|------|
| > 90% | 非常相关 | ✅ 这是最佳答案 |
| 70-90% | 相关 | ⚠️ 参考用，可能有帮助 |
| 50-70% | 部分相关 | ❌ 可尝试其他问题 |
| < 50% | 不相关 | ❌ 重新表述问题 |

## 🌐 部署到网络

### 远程访问 (局域网)

修改 `api/main.py` 中的 host：

```python
# 改为允许远程访问
uvicorn.run(
    app,
    host="0.0.0.0",  # 允许所有 IP 访问
    port=8000
)
```

然后通过机器 IP 访问：
```
http://192.168.1.100:8000
```

### 互联网部署

建议使用 Docker 或云服务：

```bash
# 使用 Docker Compose
docker-compose up

# 然后访问
http://your-domain.com
```

## 📊 系统要求

- **浏览器**: 支持 ES6 的现代浏览器
- **操作系统**: Windows / Mac / Linux
- **Python**: 3.8+
- **网络**: 本地或局域网连接

## 🎓 学习路径

1. **第一步**: 运行 `start_frontend.bat`
2. **第二步**: 访问 `http://localhost:8000`
3. **第三步**: 尝试提问并查看结果
4. **第四步**: 查看 API 文档 `/docs`
5. **第五步**: 阅读详细文档了解更多

## 📚 更多文档

| 文档 | 用途 |
|------|------|
| [FRONTEND_GUIDE.md](FRONTEND_GUIDE.md) | 前端详细指南 |
| [README.md](README.md) | 项目总体说明 |
| [BGE_PREFIX_USAGE.md](BGE_PREFIX_USAGE.md) | BGE 模型说明 |
| [ARCHITECTURE.md](ARCHITECTURE.md) | 系统架构 |

## 🔧 开发者选项

### 自定义前端

编辑 `api/frontend.html` 来修改：
- 颜色主题
- UI 布局
- 功能按钮

### 调试模式

在浏览器控制台 (F12) 运行：

```javascript
// 查看最后的 API 响应
console.log('API Response:', window.lastResponse);

// 更改 API 地址
API_URL = 'http://your-api.com';
```

## 💡 提示

- 💾 **保存结果**: 使用浏览器的打印功能保存为 PDF
- 🔗 **分享链接**: 可以直接分享 `http://localhost:8000` URL
- 📱 **移动测试**: 前端支持手机访问和响应式设计
- 🌍 **多语言**: 前端完全支持中文和其他语言

## 🎉 开始使用

现在所有准备就绪！按照以下步骤开始：

### Windows:
```
双击 start_frontend.bat
→ 在浏览器打开 http://localhost:8000
→ 开始提问！
```

### Mac/Linux:
```bash
bash start_frontend.sh
# 在浏览器打开 http://localhost:8000
# 开始提问！
```

---

**祝您使用愉快！** 🎊

有问题？查看 [FRONTEND_GUIDE.md](FRONTEND_GUIDE.md) 或 [README.md](README.md)。

**版本**: 1.0  
**最后更新**: 2026-03-06
