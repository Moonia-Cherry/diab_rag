# 🏥 医学 FAQ 知识库系统 (Diab RAG)

> **基于BGE向量模型和FAISS的医学问答检索增强系统**

![Python](https://img.shields.io/badge/Python-3.8+-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## 📋 目录

- [功能特性](#功能特性)
- [系统架构](#系统架构)
- [项目结构](#项目结构)
- [系统要求](#系统要求)
- [安装指南](#安装指南)
- [快速开始](#快速开始)
- [API 文档](#api-文档)
- [使用示例](#使用示例)
- [配置说明](#配置说明)
- [故障排除](#故障排除)
- [文档索引](#文档索引)

---

## ✨ 功能特性

### 核心功能
- ✅ **智能文档解析**: 自动解析 Word 文档中的 FAQ 结构
- ✅ **表格转换**: 智能将 Word 表格转换为 Markdown 格式
- ✅ **结构化提取**: 自动识别问题、标准答案、通俗解答三层结构
- ✅ **语义搜索**: 基于 BGE 向量模型的高精度相似度搜索
- ✅ **FAISS 加速**: 高效的向量相似度查询（支持100万+条记录）
- ✅ **REST API**: 完整的 FastAPI Web 服务接口
- ✅ **离线推理**: 纯本地计算，无需云服务调用
- ✅ **CORS 支持**: 跨域资源共享，便于前端集成

### 高级特性
- 🚀 **BGE 前缀优化**: 支持 BGE 模型的特殊前缀，提升检索精度
- 📊 **模型支持**: 自动适配 BAAI/bge-base-zh 等主流模型
- 🔄 **灵活配置**: JSON 配置文件，轻松调整模型和索引参数
- 📈 **性能优化**: 批量处理和向量缓存机制

---

## 🏗️ 系统架构

```
┌─────────────────┐
│   DOCX 文档     │ (Word 文件)
└────────┬────────┘
         │
         ▼
┌─────────────────────────────┐
│   文档解析器 (docx_parser)   │ 
│   提取: Q/A/简答            │
└────────┬────────────────────┘
         │
         ▼
┌─────────────────────────────┐
│   JSON 导出器 (export_json)  │
│   格式化: FAQ JSON          │
└────────┬────────────────────┘
         │
         ▼
┌─────────────────────────────┐
│  向量生成器 (embedding)      │
│  模型: BAAI/bge-base-zh    │
│  维度: 768                 │
└────────┬────────────────────┘
         │
         ▼
┌─────────────────────────────┐
│  FAISS 向量库 (vector_store) │
│  索引: FlatL2              │
└────────┬────────────────────┘
         │
         ▼
┌─────────────────────────────┐
│   FastAPI REST 接口         │
│   端点: /ask, /stats, /faqs │
└─────────────────────────────┘
```

---

## 📁 项目结构

```
diab_rag/
│
├── 📂 data/                          # 📊 数据文件目录
│   ├── faq.docx                     #   输入 Word 文档
│   ├── faq.json                     #   解析后的 JSON 数据
│   ├── vector_index.index           #   FAISS 向量索引
│   ├── vector_index.pkl             #   FAQ 缓存数据
│   └── faq1/                        #   其他FAQ数据集
│
├── 📂 parser/                        # 🔧 文档解析模块
│   ├── __init__.py
│   ├── docx_parser.py               #   ⭐ Word 解析器
│   └── export_json.py               #   ⭐ JSON 导出器
│
├── 📂 vector/                        # 🔍 向量处理模块
│   ├── __init__.py
│   ├── embedding.py                 #   ⭐ 向量生成器
│   └── vector_store.py              #   ⭐ 相似度搜索
│
├── 📂 api/                           # 🌐 REST API 层
│   ├── __init__.py
│   ├── main.py                      #   ⭐ FastAPI 应用
│   └── frontend.html                #   前端页面（可选）
│
├── 📄 build_index.py                # 🔨 索引构建脚本
├── 📄 config_manager.py             # ⚙️  配置管理
├── 📄 config.json                   # ⚙️  配置文件
├── 📄 test_api.py                   # 🧪 API 测试
├── 📄 test_system.py                # 🧪 单元测试
├── 📄 examples.py                   # 📚 使用示例
│
├── 📄 requirements.txt               # 📦 依赖列表
├── 📄 setup.py                      # 📦 安装配置
├── 📄 README.md                     # 📖 本文件
├── 📄 ARCHITECTURE.md               # 📖 架构详解
├── 📄 QUICKSTART.md                 # 📖 快速参考
├── 📄 DEPLOYMENT.md                 # 📖 部署指南
│
├── 📄 Dockerfile                    # 🐳 Docker 镜像
├── 📄 docker-compose.yml            # 🐳 编排配置
├── 📄 Makefile                      # 🔧 Make 命令
├── 📄 quick_start.sh                # 🚀 Linux 启动
├── 📄 quick_start.bat               # 🚀 Windows 启动
│
└── 📄 postman_collection.json       # 📮 API 测试集合
```

## 📦 系统要求

### 硬件要求
| 项目 | 最低配置 | 推荐配置 |
|-----|---------|---------|
| **CPU** | Intel i5 / AMD R5 | Intel i7 / AMD R7 |
| **内存** | 4 GB | 8 GB+ |
| **GPU** | 无要求 | NVIDIA CUDA 支持可选 |
| **磁盘** | 2 GB（含模型） | 5 GB+ |

### 软件要求
- **Python**: 3.8-3.11
- **操作系统**: Windows 10+, Ubuntu 20.04+, macOS 11+
- **对网络**: 初次运行需下载BGE模型（约600MB）

---

## 🚀 安装指南

### 步骤 1: 克隆或下载项目

```bash
# 通过 git 克隆
git clone <repository-url>
cd diab_rag

# 或直接下载 ZIP 后进入项目目录
cd diab_rag
```

### 步骤 2: 创建 Python 虚拟环境

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

验证激活成功：
```bash
# 你应该看到命令行前缀有 (venv)
(venv) $ python --version
Python 3.10.x
```

### 步骤 3: 安装依赖包

```bash
pip install --upgrade pip setuptools wheel

pip install -r requirements.txt
```

**依赖说明**:
| 包 | 版本 | 用途 |
|-----|------|------|
| `sentence-transformers` | ≥2.2.0 | BGE 向量模型 |
| `faiss-cpu` 或 `faiss-gpu` | ≥1.7.4 | 向量相似度搜索 |
| `fastapi` | ≥0.104.0 | REST API 框架 |
| `uvicorn` | ≥0.24.0 | ASGI 服务器 |
| `torch` | ≥2.0.0 | 深度学习框架 |
| `python-docx` | ≥0.8.11 | Word 文档解析 |

**首次安装补充**:
- ⏱️ 约需 5-10 分钟（取决于网络和硬件）
- 📥 将自动下载 ~600MB 的 BGE 模型
- 💾 模型缓存位置: `~/.cache/huggingface/`

### 步骤 4: 验证安装

```bash
python verify_setup.py
```

成功输出示例:
```
✓ Python 环境配置成功
✓ 所有依赖包已安装
✓ GPU 检测: [可用 / 不可用]
✓ 模型将从 Hugging Face 自动下载
```

---

## ⚡ 快速开始

### 3 分钟快速开始

#### 第 1 步: 创建示例数据（可选）

```bash
python build_index.py --create-sample
```

这会创建一个包含 100 条医学 FAQ 的示例 `data/faq.docx` 文件。

#### 第 2 步: 构建向量索引

```bash
python build_index.py
```

过程输出：
```
[1/4] 正在解析 DOCX 文件...
      ✓ 成功解析 100 个 FAQ

[2/4] 正在导出为 JSON...
      ✓ 已导出到 data/faq.json

[3/4] 正在生成向量嵌入 (BGE 模型)...
      ✓ 向量维度: 768
      ✓ 耗时: 2.34 秒

[4/4] 正在构建 FAISS 索引...
      ✓ 索引类型: FlatL2
      ✓ 已保存到 data/vector_index.index

✓ 全部完成！FAQ 总数: 100
```

#### 第 3 步: 启动 API 服务

```bash
python api/main.py
```

成功启动后显示：
```
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     Application startup complete
```

#### 第 4 步: 测试 API

**方式 1：访问 Web 文档**
- 打开浏览器访问: http://localhost:8000/docs
- 在页面右侧点击 "Try it out" 进行交互测试

**方式 2：命令行测试**
```bash
python test_api.py interactive
```

**方式 3：cURL 测试**
```bash
curl -X POST "http://localhost:8000/ask" \
  -H "Content-Type: application/json" \
  -d '{"question": "血糖低了怎么办？", "k": 3}'
```

**示例响应**:
```json
{
  "success": true,
  "message": "找到 3 个相关 FAQ",
  "data": [
    {
      "id": 1,
      "question": "低血糖的急救方法",
      "answer": "遵循\"151515\"原则...",
      "simple_answer": "吃糖+等15分钟+再检测",
      "similarity": 0.9234
    }
  ]
}
```

---

## 📡 API 文档

### 基础信息

- **服务地址**: http://localhost:8000
- **API 文档**: http://localhost:8000/docs (Swagger UI)
- **API 测试**: http://localhost:8000/redoc (ReDoc)

### 端点 1: 问答查询

#### `POST /ask`

提问并返回最相关的 FAQ 列表。

**请求示例**:
```bash
curl -X POST "http://localhost:8000/ask" \
  -H "Content-Type: application/json" \
  -d '{
    "question": "血糖监测频率是多少？",
    "k": 5
  }'
```

**请求参数**:
| 参数 | 类型 | 必需 | 默认值 | 范围 | 说明 |
|-----|------|------|-------|-----|------|
| `question` | string | ✓ | - | 1-500字 | 用户的查询问题 |
| `k` | integer | | 3 | 1-20 | 返回的相关 FAQ 数量 |

**成功响应** (200):
```json
{
  "success": true,
  "message": "找到 3 个相关 FAQ",
  "data": [
    {
      "id": 10,
      "question": "血糖监测频率建议",
      "answer": "根据血糖控制情况...",
      "simple_answer": "新诊断患者：每日4-8次",
      "similarity": 0.9534
    },
    {
      "id": 11,
      "question": "如何正确使用血糖仪",
      "answer": "血糖监测步骤...",
      "simple_answer": "清洁手指→采血→等待→读数",
      "similarity": 0.8876
    }
  ]
}
```

**参数说明**:
- `similarity`: 相似度分数 (0.0-1.0)
  - 0.95+: 非常高的相关性 ⭐⭐⭐
  - 0.85-0.95: 高相关性 ⭐⭐
  - 0.70-0.85: 中等相关性 ⭐
  - 0.70以下: 低相关性

**错误响应** (400):
```json
{
  "success": false,
  "message": "问题长度不能超过500字",
  "data": null
}
```

---

### 端点 2: 获取统计信息

#### `GET /stats`

获取知识库统计信息。

**请求示例**:
```bash
curl "http://localhost:8000/stats"
```

**响应**:
```json
{
  "total_faqs": 100,
  "embedding_dim": 768,
  "index_type": "flat",
  "model_name": "BAAI/bge-base-zh",
  "use_bge_prefix": true
}
```

---

### 端点 3: 分页查询所有 FAQ

#### `GET /faqs`

分页获取所有 FAQ 列表。

**参数**:
| 参数 | 类型 | 默认值 | 范围 | 说明 |
|-----|------|-------|-----|------|
| `skip` | integer | 0 | 0+ | 跳过记录数 |
| `limit` | integer | 10 | 1-100 | 返回记录数 |

**请求示例**:
```bash
curl "http://localhost:8000/faqs?skip=0&limit=5"
```

**响应**:
```json
{
  "total": 100,
  "skip": 0,
  "limit": 5,
  "data": [
    {
      "id": 0,
      "question": "什么是糖尿病？",
      "answer": "糖尿病是...",
      "simple_answer": "一种代谢disease"
    }
  ]
}
```

---

## 💻 使用示例

### 示例 1: Python 直接调用

```python
from vector.vector_store import VectorStore

# 加载向量库
vector_store = VectorStore.load("data/vector_index")

# 执行搜索
query = "血糖低了怎么办？"
results = vector_store.search(query, k=3)

# 处理结果
for result in results:
    print(f"Q: {result['question']}")
    print(f"A: {result['simple_answer']}")
    print(f"相似度: {result['similarity']:.4f}\n")
```

### 示例 2: Python 调用 REST API

```python
import requests

BASE_URL = "http://localhost:8000"

# 发起查询
response = requests.post(
    f"{BASE_URL}/ask",
    json={
        "question": "血糖低了怎么办？",
        "k": 3
    }
)

# 处理响应
if response.status_code == 200:
    result = response.json()
    if result["success"]:
        for faq in result["data"]:
            print(f"相似度: {faq['similarity']:.4f}")
            print(f"问题: {faq['question']}")
            print(f"简答: {faq['simple_answer']}\n")
```

### 示例 3: JavaScript/Node.js 调用

```javascript
async function queryFAQ(question, k = 3) {
  const response = await fetch("http://localhost:8000/ask", {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify({ question, k })
  });

  const data = await response.json();
  
  if (data.success) {
    data.data.forEach(faq => {
      console.log(`Q: ${faq.question}`);
      console.log(`A: ${faq.simple_answer}`);
      console.log(`相似度: ${faq.similarity.toFixed(4)}\n`);
    });
  }
}

// 调用
queryFAQ("血糖低了怎么办？", 5);
```

### 示例 4: 集成到 LLM 应用

```python
from vector.vector_store import VectorStore
import anthropic

# 初始化向量库和 LLM
vector_store = VectorStore.load("data/vector_index")
client = anthropic.Anthropic()

def query_with_context(question: str) -> str:
    # 1. 从向量库检索相关 FAQ
    relevant_faqs = vector_store.search(question, k=3)
    
    # 2. 构建上下文
    context = "\n\n".join([
        f"Q: {faq['question']}\nA: {faq['answer']}"
        for faq in relevant_faqs
    ])
    
    # 3. 调用 LLM
    prompt = f"""你是一位医学专家。基于以下医学知识库中的 FAQ，回答用户的问题。

医学知识库：
{context}

用户问题：{question}

请基于上述知识库信息进行专业的医学回答。"""
    
    message = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=1024,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    
    return message.content[0].text

# 使用
answer = query_with_context("血糖低了怎么办？")
print(answer)
```

---

## ⚙️ 配置说明

### 配置文件 (`config.json`)

```json
{
  "model_name": "BAAI/bge-base-zh",
  "use_bge_prefix": true,
  "index_type": "flat",
  "embedding_dim": 768,
  "version": "1.0"
}
```

**配置参数说明**:

| 参数 | 类型 | 默认值 | 选项 | 说明 |
|-----|------|-------|-----|------|
| `model_name` | string | `BAAI/bge-base-zh` | 见下表 | embedding 模型 |
| `use_bge_prefix` | boolean | `true` | true/false | 启用 BGE 前缀优化 |
| `index_type` | string | `flat` | flat/ivf | FAISS 索引类型 |
| `embedding_dim` | integer | 768 | 384/768 | 向量维度 |
| `version` | string | `1.0` | - | 配置版本 |

### 支持的 Embedding 模型

| 模型名 | 维度 | 性能 | 适用场景 |
|-------|------|------|---------|
| **BAAI/bge-base-zh** | 768 | ⭐⭐⭐⭐⭐ | 中文通用语义搜索（推荐） |
| BAAI/bge-small-zh | 384 | ⭐⭐⭐⭐ | 快速推理/低资源环境 |
| sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 | 384 | ⭐⭐⭐ | 多语言支持 |

### 修改配置

```python
from config_manager import ConfigManager

# 读取配置
config = ConfigManager()
model = config.get("model_name")
use_prefix = config.get("use_bge_prefix")

# 根据需要修改配置文件
```

---

## 🔧 故障排除

### 问题 1: 模块导入错误

**错误信息**:
```
ModuleNotFoundError: No module named 'sentence_transformers'
```

**解决方案**:
```bash
pip install -r requirements.txt --upgrade
```

---

### 问题 2: 端口被占用

**错误信息**:
```
OSError: [Errno 48] Address already in use
```

**解决方案**:

在 `api/main.py` 中修改端口：
```python
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8001)  # 改为 8001
```

或者杀死占用进程 (Windows):
```bash
netstat -ano | findstr :8000
taskkill /PID <PID> /F
```

---

### 问题 3: 向量索引不存在

**错误信息**:
```
FileNotFoundError: Vector index not found
```

**解决方案**:
```bash
# 重新构建索引
python build_index.py --create-sample
python build_index.py
```

---

### 问题 4: CUDA/GPU 相关错误

**错误信息**:
```
RuntimeError: CUDA out of memory
```

**解决方案**:
- 使用 CPU 版本的 FAISS:
  ```bash
  pip uninstall faiss-gpu -y
  pip install faiss-cpu
  ```

---

### 问题 5: 模型下载失败

**错误信息**:
```
Connection timeout when downloading from Hugging Face
```

**解决方案**:
1. 检查网络连接
2. 手动下载模型:
   ```bash
   huggingface-cli download BAAI/bge-base-zh
   ```
3. 使用代理配置

---

## 📚 文档索引

| 文档 | 用途 | 适合人群 |
|-----|------|---------|
| [START_HERE.md](START_HERE.md) | 30秒快速开始 | 新手用户 |
| [README.md](README.md) | 完整使用文档 | 所有用户 |
| [ARCHITECTURE.md](ARCHITECTURE.md) | 系统架构详解 | 开发者 |
| [QUICKSTART.md](QUICKSTART.md) | 快速参考手册 | 常用查询 |
| [DEPLOYMENT.md](DEPLOYMENT.md) | 生产部署指南 | 运维人员 |
| [BGE_PREFIX_SYSTEM.md](BGE_PREFIX_SYSTEM.md) | BGE 前缀优化 | 高级用户 |

---

## 🎯 常见用途

### 用途 1: 医学知识库搜索

```bash
# 1. 准备 Word 文档 (data/faq.docx)
# 2. 构建索引
python build_index.py

# 3. 启动 API
python api/main.py

# 4. 在应用中调用 /ask 端点
```

### 用途 2: 离线集成到 LLM 应用

```python
from vector.vector_store import VectorStore

vector_store = VectorStore.load("data/vector_index")
results = vector_store.search(user_question, k=3)
# 将结果作为 LLM 的上下文
```

### 用途 3: 文档管理系统

```bash
# 支持多个 FAQ 数据集
# 可在 data/faq1/, data/faq2/ 等目录存储不同数据集
```

---

## 🔐 许可证

MIT License - 详见 [LICENSE](LICENSE) 文件

---

## 👥 贡献

欢迎提交 Issue 和 Pull Request！

---

## 📞 支持

- 📖 查看文档
- 🐛 提交 Issue
- 💬 讨论和反馈

---

**最后更新**: 2026年3月6日
  console.log("Q:", faq.question);
  console.log("A:", faq.simple_answer);
});
```

## 向量模型说明

### 使用的预训练模型

**all-MiniLM-L6-v2**
- 大小: 92 MB
- 向量维度: 384
- 特点: 轻量、快速、质量可靠
- 支持语言: 多语言

### 替代模型

如需更高质量的向量表示，可修改 `build_index.py` 中的模型名称:

```python
embedding_model = EmbeddingModel(
    model_name="all-mpnet-base-v2"  # 质量更好，模型更大
)
```

其他可选模型:
- `all-mpnet-base-v2`: 最高质量 (430M)
- `paraphrase-multilingual-MiniLM-L12-v2`: 多语言优化
- `paraphrase-MiniLM-L6-v2`: 轻量级替代

详见: https://www.sbert.net/docs/pretrained_models.html

## 常见问题

### Q1: 首次运行为什么很慢？
**A**: 首次运行需要下载预训练模型（约 92MB）。之后会缓存在本地，速度会变快。

### Q2: 如何处理 DOCX 文件中的特殊格式？
**A**: 系统会自动识别以下内容：
- 标准答案: "答：" 开头
- 通俗解答: "【通俗解答】" 标记或红色字体
- 表格: 自动转换为 Markdown

### Q3: 如何提高搜索效果？
**A**: 可以尝试：
1. 更换高质量的向量模型 (如 all-mpnet-base-v2)
2. 微调问题的表述方式
3. 增加 FAQ 数据量

### Q4: 向量库支持更新吗？
**A**: 目前需要重新构建。可以通过以下步骤更新：
```bash
# 更新 data/faq.docx
python build_index.py  # 重新构建索引
python api/main.py     # 重启服务
```

## 性能参数

| 参数 | 值 |
|-----|-----|
| 向量维度 | 384 |
| 索引类型 | FlatL2 |
| 单个查询时间 | ~10-50ms |
| 内存占用（100条FAQ） | ~50-100MB |

## 扩展指南

### 添加自定义预处理

编辑 `parser/docx_parser.py` 中的 `parse()` 方法:

```python
def parse(self) -> List[Dict[str, Any]]:
    # 添加自定义逻辑
    pass
```

### 使用不同的向量数据库

替换 `vector/vector_store.py` 中的 FAISS:
- Weaviate
- Milvus
- Pinecone

## 许可证

MIT License

## 贡献指南

欢迎提交 Issue 和 Pull Request！

## 技术栈

- **文档解析**: python-docx
- **深度学习**: sentence-transformers, PyTorch
- **向量数据库**: FAISS
- **Web 框架**: FastAPI, Uvicorn
- **数据处理**: Numpy, Pandas
- **类型检查**: Pydantic

## 联系方式

如有问题，请提交 GitHub Issue 或发送邮件。

---

**更新时间**: 2026-03-06  
**版本**: 1.0.0
