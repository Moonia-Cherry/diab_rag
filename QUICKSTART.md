# 快速参考指南

## 📋 命令速查

### 项目初始化

```bash
# 1. 安装依赖（第一次）
pip install -r requirements.txt

# 2. 创建示例数据
python build_index.py --create-sample

# 3. 构建向量索引
python build_index.py
```

### 启动服务

```bash
# 方式 1: 直接启动 (推荐用于开发)
python api/main.py

# 方式 2: 使用 Gunicorn (推荐用于生产)
gunicorn -w 4 -b 0.0.0.0:8000 api.main:app

# 方式 3: 使用 Docker
docker run -p 8000:8000 -v $(pwd)/data:/app/data medical-faq-rag:latest

# 方式 4: 快速启动脚本
bash quick_start.sh      # Linux/Mac
quick_start.bat          # Windows
```

### 测试 API

```bash
# 基础测试
python test_api.py test

# 交互模式
python test_api.py interactive

# 性能测试
python test_api.py benchmark

# 使用 curl
curl -X POST "http://localhost:8000/ask" \
  -H "Content-Type: application/json" \
  -d '{"question": "血糖低了怎么办？", "k": 3}'
```

### 开发工作流

```bash
# 运行示例
python examples.py

# 运行单元测试
python -m pytest test_system.py -v

# 代码质量检查
flake8 parser vector api
black parser vector api

# 使用 Make
make install              # 安装依赖
make test                 # 运行测试
make run-api             # 启动 API
make quick-start         # 快速启动
```

## 🔗 API 端点

### POST /ask - 提问查询

**最常用的接口**

```bash
curl -X POST "http://localhost:8000/ask" \
  -H "Content-Type: application/json" \
  -d '{
    "question": "血糖低了怎么办？",
    "k": 3
  }'
```

**响应示例**:
```json
{
  "success": true,
  "message": "找到 3 个相关 FAQ",
  "data": [
    {
      "id": 29,
      "question": "糖尿病低血糖如何急救？",
      "answer": "遵循\"151515\"原则...",
      "simple_answer": "记住\"151515\"...",
      "similarity": 0.9234
    }
  ]
}
```

### GET /stats - 统计信息

```bash
curl "http://localhost:8000/stats"
```

**响应示例**:
```json
{
  "total_faqs": 100,
  "embedding_dim": 384,
  "index_type": "flat"
}
```

### GET /faqs - FAQ 列表

```bash
curl "http://localhost:8000/faqs?skip=0&limit=5"
```

## 📁 重要文件功能对照表

| 文件 | 功能 | 运行方式 |
|-----|-----|--------|
| `docx_parser.py` | 解析 Word 文档 | 模块导入 |
| `export_json.py` | 导出为 JSON | 模块导入 |
| `embedding.py` | 生成文本向量 | 模块导入 |
| `vector_store.py` | 向量搜索引擎 | 模块导入 |
| `main.py` | REST API 服务 | `python api/main.py` |
| `build_index.py` | 构建索引 | `python build_index.py` |
| `examples.py` | 使用示例 | `python examples.py` |
| `test_api.py` | API 测试 | `python test_api.py` |
| `test_system.py` | 单元测试 | `python -m pytest` |

## 🚀 常见任务

### 任务 1: 启动完整系统

```bash
# 第一次运行（完整设置）
python build_index.py --create-sample
python build_index.py --preview
python api/main.py
```

或使用一键启动:
```bash
bash quick_start.sh
```

### 任务 2: 更新 FAQ 数据

```bash
# 编辑 data/faq.docx
# 然后重新构建索引
python build_index.py --preview

# 重启 API（如已启动）
# 或 Ctrl+C 后重新运行
python api/main.py
```

### 任务 3: 测试搜索功能

```bash
# 启动 API (如未启动)
python api/main.py

# 在另一个终端运行测试
python test_api.py interactive
```

### 任务 4: 性能调优

```bash
# 基准测试
python test_api.py benchmark

# 修改配置并重新构建
# 编辑 build_index.py 中的参数

# 清理旧索引
rm data/vector_index.*

# 重新构建
python build_index.py
```

### 任务 5: Docker 部署

```bash
# 构建镜像
docker build -t medical-faq:latest .

# 运行容器
docker run -p 8000:8000 \
  -v ./data:/app/data \
  medical-faq:latest

# 或使用 Docker Compose
docker-compose up -d
```

## 🐛 常见问题快速解决

| 问题 | 解决方案 |
|-----|--------|
| `ModuleNotFoundError: No module named 'sentence_transformers'` | 运行 `pip install -r requirements.txt` |
| `FileNotFoundError: data/faq.docx` | 运行 `python build_index.py --create-sample` |
| `connection refused (localhost:8000)` | 确保 API 已启动: `python api/main.py` |
| 模型下载缓慢 | 使用代理或预下载模型到缓存目录 |
| 内存不足 | 减少批大小或使用 CPU 而非 GPU |
| 搜索结果不准确 | 换用更好的 embedding 模型 (all-mpnet-base-v2) |

## 📊 性能参考

### 单机 (4核 CPU, 8GB 内存)

| 操作 | 耗时 |
|-----|-----|
| 解析 100 个 FAQ | 2 秒 |
| 生成向量 100 个 FAQ | 5 秒 |
| 单次搜索 | 50 毫秒 |
| 批量搜索 (100 queries) | 5 秒 |

### 可扩展性

| 规模 | 索引大小 | 内存占用 | 搜索时间 |
|-----|--------|--------|--------|
| 100 FAQ | 15MB | 500MB | ~50ms |
| 1,000 FAQ | 150MB | 1.5GB | ~50ms |
| 10,000 FAQ | 1.5GB | 10GB+ | ~100ms (需 IVF) |
| 100,000+ FAQ | 15GB+ | 100GB+ | 需云平台 |

## 🔑 关键代码片段

### 自定义 Embedding 模型

```python
from vector.embedding import EmbeddingModel

# 改用更好的模型
model = EmbeddingModel("all-mpnet-base-v2")  # 430M, 更好质量
```

### 自定义数据预处理

```python
from parser.docx_parser import DocxParser

parser = DocxParser("data/faq.docx")
faqs = parser.parse()

# 后处理
faqs = [faq for faq in faqs if len(faq['question']) > 5]
```

### 自定义搜索阈值

```python
from vector.vector_store import VectorStore

store = VectorStore.load("data/vector_index")

# 搜索并过滤低相似度结果
results = store.search("查询", k=10)
filtered = [r for r in results if r['similarity'] > 0.7]
```

## 📚 文档导航

| 文档 | 内容 |
|-----|-----|
| README.md | 项目概述、快速开始、API 文档 |
| ARCHITECTURE.md | 项目结构、模块说明、数据流 |
| DEPLOYMENT.md | 部署配置、Docker、生产环境 |
| QUICKSTART.md | 本文件 - 快速参考 |

## 💾 备份和恢复

### 备份重要数据

```bash
# 备份向量索引和数据
tar -czf backup_$(date +%Y%m%d_%H%M%S).tar.gz \
  data/vector_index.* \
  data/faq.json

# 列出备份
ls -lh backup_*.tar.gz
```

### 恢复

```bash
# 解压备份
tar -xzf backup_20240306_120000.tar.gz
```

## 🔍 调试技巧

### 启用详细日志

```bash
# 在启动时启用调试
PYTHONUNBUFFERED=1 python api/main.py
```

### 检查模型状态

```python
from vector.embedding import EmbeddingModel

model = EmbeddingModel()
print(f"模型维度: {model.get_embedding_dim()}")
print(f"模型已加载: OK")
```

### 分析查询性能

```bash
# 安装性能分析工具
pip install line_profiler

# 使用 kernprof
kernprof -l -v api/main.py
```

---

**快速参考版本**: 1.0.0  
**最后更新**: 2026-03-06
