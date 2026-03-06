# 📌 项目快速导航

## 🎯 立即开始 (最常用)

### 🚀 最简单的方式
```bash
# Windows - 双击运行
start_frontend.bat

# Linux/Mac - 运行命令
bash start_frontend.sh

# 然后在浏览器打开 http://localhost:8000
```

---

## 📖 文档导航

### 🆕 新手必读（推荐按顺序阅读）
1. **[START_FRONTEND.md](START_FRONTEND.md)** ⭐ 
   - 快速启动前端 (30秒)
   - 最常见问题解答
   - 新手友好

2. **[COMPLETE_SUMMARY.md](COMPLETE_SUMMARY.md)** ⭐
   - 项目总体概览
   - 功能与特性总结
   - 使用场景说明

### 📚 详细文档

| 文档 | 用途 | 时间 |
|------|------|------|
| [FRONTEND_GUIDE.md](FRONTEND_GUIDE.md) | 前端详细使用指南 | 10分钟 |
| [FRONTEND_IMPLEMENTATION.md](FRONTEND_IMPLEMENTATION.md) | 前端实现技术细节 | 15分钟 |
| [BGE_PREFIX_USAGE.md](BGE_PREFIX_USAGE.md) | BGE前缀模式详解 | 15分钟 |
| [BGE_PREFIX_IMPLEMENTATION.md](BGE_PREFIX_IMPLEMENTATION.md) | 前缀系统实现细节 | 20分钟 |
| [ARCHITECTURE.md](ARCHITECTURE.md) | 系统架构设计 | 20分钟 |
| [DEPLOYMENT.md](DEPLOYMENT.md) | 生产部署指南 | 25分钟 |
| [README.md](README.md) | 项目主文档 | 15分钟 |

---

## 🔨 常用命令

### 基础操作
```bash
# 创建示例数据
python build_index.py --create-sample

# 构建索引（启用BGE前缀 - 默认）
python build_index.py

# 构建索引（禁用BGE前缀）
python build_index.py --no-bge-prefix

# 启动 API 和前端
python api/main.py

# 检查系统配置
python check_bge_prefix.py
```

### 测试
```bash
# 单元测试
python -m pytest test_system.py -v

# API 测试
python test_api.py test

# 交互式测试
python test_api.py interactive

# 性能测试
python test_api.py benchmark
```

---

## 🌐 访问地址 (启动后)

| 功能 | 地址 | 说明 |
|------|------|------|
| 📱 **前端页面** | http://localhost:8000 | 主应用 |
| 📚 **API 文档** | http://localhost:8000/docs | Swagger |
| 📖 **ReDoc** | http://localhost:8000/redoc | ReDoc文档 |

---

## 📁 项目文件速查

### 核心功能文件
```
api/
├── frontend.html        ⭐ Web 前端应用
├── main.py             ⭐ FastAPI 后端
├── __init__.py
```

### 数据处理
```
parser/
├── docx_parser.py      📄 Word 文档解析
├── export_json.py      📄 JSON 导出
├── __init__.py
```

### 向量处理
```
vector/
├── embedding.py        🤖 Embedding 模型 (BGE)
├── vector_store.py     📊 FAISS 向量索引
├── __init__.py
```

### 配置与启动
```
根目录/
├── config_manager.py          ⚙️ 配置管理
├── check_bge_prefix.py        🔍 检查工具
├── build_index.py             🔨 索引构建
├── start_frontend.bat         🚀 Windows启动
├── start_frontend.sh          🚀 Linux/Mac启动
├── config.json                ⚙️ 系统配置
├── requirements.txt           📦 依赖列表
```

### 数据目录
```
data/
├── faq.docx           📄 输入文档
├── faq.json           📋 JSON数据
├── vector_index.index 🗂️ FAISS索引
├── vector_index.pkl   💾 向量数据
```

---

## ✨ 主要特性

### 🎨 前端特性
- ✅ 现代化 Web 界面
- ✅ 实时状态显示
- ✅ 响应式设计
- ✅ 流畅交互
- ✅ 错误处理

### 🔍 搜索特性
- ✅ 语义理解
- ✅ BGE 前缀模式
- ✅ 相似度评分
- ✅ 中文支持
- ✅ 多结果返回

### ⚙️ 配置特性
- ✅ 前缀模式选择
- ✅ 自动配置保存
- ✅ 灵活定制
- ✅ 完整诊断工具

### 🚀 启动特性
- ✅ 一键启动脚本
- ✅ 自动初始化
- ✅ 智能检测
- ✅ 友好提示

---

## 🎯 使用场景

### 场景1: 快速查询
```
用户输入: "血糖低可以吃什么？"
系统显示: 3个相关FAQ，带匹配度和详细答案
时间: < 100ms
```

### 场景2: 医学教学
```
讲师在课堂演示
学生实时提问
系统智能推荐
提升教学效率
```

### 场景3: 医疗咨询
```
前台患者提问
自助查询常见问题
医生快速参考
改善服务体验
```

---

## 🆘 快速故障排除

| 问题 | 解决方案 |
|------|----------|
| 无法启动 | 检查 Python 3.8+, pip install -r requirements.txt |
| 无法连接 API | 确认 http://localhost:8000 可访问 |
| 搜索无结果 | 运行 build_index.py --create-sample 创建数据 |
| 前端加载慢 | 检查网络连接，清除浏览器缓存 |
| CORS 错误 | 确保通过 http://localhost:8000 访问 |

---

## 📊 系统要求

| 项目 | 要求 | 说明 |
|------|------|------|
| Python | 3.8+ | 推荐 3.10+ |
| 浏览器 | 现代浏览器 | Chrome 60+, Firefox 55+ |
| 内存 | 512 MB+ | 推荐 1GB+ |
| 磁盘 | 500 MB | 包括模型 |
| 网络 | 本地/局域网 | 支持互联网部署 |

---

## 🎓 学习路线

```
新手
├─ [START_FRONTEND.md] (5分钟)
│  └─ 快速启动和运行
├─ [FRONTEND_GUIDE.md] (10分钟)
│  └─ 了解前端功能
└─ 开始使用!

进阶
├─ [FRONTEND_IMPLEMENTATION.md] (15分钟)
│  └─ 理解前端实现
├─ [BGE_PREFIX_USAGE.md] (15分钟)
│  └─ 掌握精细调优
└─ 自定义功能

专家
├─ [ARCHITECTURE.md] (20分钟)
│  └─ 系统架构设计
├─ [DEPLOYMENT.md] (25分钟)
│  └─ 生产环境部署
└─ 大规模应用
```

---

## 💻 命令速查表

```bash
# 快速启动 (推荐)
./start_frontend.bat                # Windows
bash start_frontend.sh              # Linux/Mac

# 手动步骤
python build_index.py --create-sample
python build_index.py
python api/main.py

# 配置和检查
python check_bge_prefix.py         # 检查配置
cat config.json                    # 查看配置

# 测试
python test_api.py test            # API 测试
python test_system.py              # 单元测试
python examples.py                 # 示例脚本

# 构建 Docker (可选)
docker build -t faq-db .
docker-compose up
```

---

## 📞 获取帮助

### 遇到问题？
1. 查看 [START_FRONTEND.md](START_FRONTEND.md) 常见问题
2. 查看 [FRONTEND_GUIDE.md](FRONTEND_GUIDE.md) 故障排除
3. 查看 [DEPLOYMENT.md](DEPLOYMENT.md) 部署问题

### 想了解更多？
- 📖 查看详细文档
- 🔍 搜索 README.md
- 💬 查看代码注释

---

## ✅ 完成清单

- [x] 后端 API (FastAPI)
- [x] 前端应用 (HTML5)
- [x] 向量索引 (FAISS)
- [x] BGE 前缀模式
- [x] 配置系统
- [x] 启动脚本
- [x] 完整文档
- [x] 测试工具

---

## 🎉 开始使用

现在所有准备就绪！选择您的操作系统：

### Windows 👇
```
双击 start_frontend.bat
↓
访问 http://localhost:8000
↓
开始提问！
```

### Linux/Mac 👇
```bash
bash start_frontend.sh
# 访问 http://localhost:8000
# 开始提问！
```

---

**版本**: 1.0  
**最后更新**: 2026-03-06  
**状态**: ✅ 生产就绪

祝您使用愉快！🎊
