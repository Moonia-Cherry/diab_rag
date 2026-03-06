# 前端使用指南

## 🚀 快速开始

### 方式 1: 启动 API 服务（推荐）

```bash
# 1. 构建索引
python build_index.py --create-sample
python build_index.py

# 2. 启动 API 和前端
python api/main.py

# 3. 在浏览器打开
http://localhost:8000
```

### 方式 2: 手动访问前端文件

如果 API 服务已启动，也可以直接在浏览器打开：

```bash
# 直接打开 frontend.html
file:///e:/Code/diab_rag/api/frontend.html
```

**注意**: 直接打开本地文件时，CORS 限制可能导致无法连接到 API。建议通过 API 服务访问。

## 📋 前端功能

### 1. 提问查询
- 输入医学问题
- 设置返回结果数量（1-20）
- 点击"搜索"按钮或按 Ctrl+Enter

### 2. 搜索结果
展示最相关的 FAQ，包括：
- **问题**: 来自知识库的 FAQ 问题
- **详细答案**: 专业的医学答案
- **通俗解答**: 简化的概念解释
- **匹配度**: 相似度百分比

### 3. 系统统计
- API 状态：API 连接状态
- 知识库统计：FAQ 数量、向量维度、索引类型
- 模型配置：使用的 Embedding 模型、BGE 前缀模式

## 🎨 UI 特性

- ✅ 深色导航栏 + 渐变背景
- ✅ 响应式设计（支持移动设备）
- ✅ 实时状态指示
- ✅ 加载动画
- ✅ 错误提示
- ✅ 相似度可视化

## 🔗 API 端点

前端调用的主要 API 端点：

### 1. POST /ask - 查询
```javascript
fetch('http://localhost:8000/ask', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({
        question: "血糖低了怎么办？",
        k: 3
    })
})
```

### 2. GET /stats - 获取统计信息
```javascript
fetch('http://localhost:8000/stats')
```

### 3. GET /faqs - 获取 FAQ 列表（分页）
```javascript
fetch('http://localhost:8000/faqs?skip=0&limit=10')
```

## 🆘 故障排除

### 问题 1: "无法连接到 API"
**原因**: API 服务未启动  
**解决方案**: 运行 `python api/main.py`

### 问题 2: "CORS 错误"
**原因**: 跨域请求被拒绝  
**解决方案**: 确保通过 `http://localhost:8000` 访问，而不是文件协议

### 问题 3: "404 未找到"
**原因**: frontend.html 文件不存在  
**解决方案**: 确保文件在 `api/frontend.html` 路径

### 问题 4: "搜索返回 0 结果"
**原因**: 索引未构建  
**解决方案**: 运行 `python build_index.py --create-sample && python build_index.py`

## 📱 浏览器兼容性

- ✅ Chrome/Edge (最新版)
- ✅ Firefox (最新版)
- ✅ Safari (最新版)
- ✅ 移动浏览器 (iOS Safari, Chrome Mobile)

## 🎯 使用技巧

### 提升搜索效果的方法

1. **使用完整的问题**: ❌ "血糖?" → ✅ "血糖低了怎么办？"
2. **描述具体症状**: ❌ "感觉不好" → ✅ "头晕、出冷汗"
3. **使用医学术语**: ❌ "不能吃的东西" → ✅ "禁忌食物"

### 理解搜索结果

- **匹配度 > 90%**: 非常相关，是最佳答案
- **匹配度 70-90%**: 相关，可能也有帮助
- **匹配度 < 70%**: 参考用，可以尝试其他问题

### 导出结果

使用浏览器的截图或打印功能保存结果：
- Chrome: `Ctrl+P` 打印为 PDF
- Firefox: `Ctrl+P` 打印为 PDF

## 🔧 高级功能

### 更改 API 地址

如需连接到不同的 API 地址，编辑 `frontend.html` 中的这一行：

```javascript
const API_URL = 'http://localhost:8000';
// 改为你的 API 地址
const API_URL = 'http://your-api-server.com';
```

### 自定义颜色方案

编辑 CSS 变量来改变配色：

```html
/* 在 <style> 中修改 */
body {
    background: linear-gradient(135deg, [颜色1] 0%, [颜色2] 100%);
}
```

## 📊 性能优化

当处理大量 FAQ 时（> 1000）：

1. **增加超时时间**:
   ```javascript
   const timeout = 10000; // 10 秒
   ```

2. **分批查询**:
   ```javascript
   const resultCount = 5; // 减少返回数量
   ```

3. **使用 IVF 索引**:
   ```bash
   python build_index.py --index-type=ivf
   ```

## 🌐 部署到服务器

### 在生产环境部署

1. **修改 CORS 设置** (api/main.py):
   ```python
   allow_origins=["https://your-domain.com"]
   ```

2. **使用 HTTPS**:
   ```bash
   # 使用 Nginx 反向代理
   # 配置 SSL 证书
   ```

3. **设置反向代理**:
   ```nginx
   server {
       listen 443 ssl;
       server_name your-domain.com;
       
       location / {
           proxy_pass http://localhost:8000;
           proxy_set_header Host $host;
       }
   }
   ```

## 📚 相关文档

- [README.md](../README.md) - 项目总体说明
- [ARCHITECTURE.md](../ARCHITECTURE.md) - 系统架构
- [BGE_PREFIX_USAGE.md](../BGE_PREFIX_USAGE.md) - BGE 前缀使用

## 💬 反馈

如遇到问题或有建议，请查看相关文档或修改配置。

---

**版本**: 1.0  
**最后更新**: 2026-03-06
