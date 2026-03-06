# 项目文件结构详解

## 项目目录树

```
diab_rag/
│
├── data/                        # 📁 数据文件目录
│   ├── faq.docx                #   输入 Word 文档（FAQ 来源）
│   ├── faq.json                #   解析后的 JSON 格式数据
│   ├── vector_index.index      #   FAISS 向量索引文件
│   └── vector_index.pkl        #   FAQ 数据和 Embedding 缓存
│
├── parser/                      # 📁 文档解析模块
│   ├── __init__.py             #   包初始化文件
│   ├── docx_parser.py          #   ⭐ DOCX 文档解析器
│   │                          #      功能: 解析 Word 文档，提取 FAQ
│   │                          #      核心类: DocxParser
│   │                          #      输出: List[Dict] (id, question, answer, simple_answer)
│   │
│   └── export_json.py          #   ⭐ JSON 导出器
│                              #      功能: 保存/加载 FAQ 为 JSON 格式
│                              #      核心类: JsonExporter
│
├── vector/                      # 📁 向量处理模块
│   ├── __init__.py             #   包初始化文件
│   ├── embedding.py            #   ⭐ Embedding 向量生成
│   │                          #      功能: 使用 sentence-transformers 生成文本向量
│   │                          #      核心类: EmbeddingModel
│   │                          #      模型: all-MiniLM-L6-v2 (384维向量)
│   │
│   └── vector_store.py         #   ⭐ FAISS 向量数据库
│                              #      功能: 高效的语义相似度搜索
│                              #      核心类: VectorStore
│                              #      索引类型: FlatL2 (可改为 IVF)
│
├── api/                         # 📁 REST API 服务
│   ├── __init__.py             #   包初始化文件
│   └── main.py                 #   ⭐ FastAPI 应用入口
│                              #      功能: 提供 REST API 接口
│                              #      端点: /ask (POST), /stats (GET), /faqs (GET)
│                              #      框架: FastAPI + Uvicorn
│
├── build_index.py              # 📄 索引构建脚本 (🔴 重要)
│                              #   流程: DOCX → JSON → Embedding → FAISS
│                              #   命令: python build_index.py
│                              #   选项: --create-sample, --preview
│
├── examples.py                 # 📄 使用示例脚本
│                              #   演示所有模块的用法
│                              #   运行: python examples.py [1-5]
│
├── test_api.py                 # 📄 API 测试客户端
│                              #   功能: 测试 API、交互模式、性能测试
│                              #   命令: python test_api.py {test|interactive|benchmark}
│
├── test_system.py              # 📄 单元测试
│                              #   运行: python -m pytest test_system.py -v
│
├── requirements.txt            # 📄 Python 依赖列表
│
├── setup.py                    # 📄 包安装配置
│
├── README.md                   # 📄 项目主文档 (从这里开始)
│                              #   包含: 功能说明、快速开始、API 文档、使用示例
│
├── DEPLOYMENT.md               # 📄 部署配置文档
│                              #   内容: 本地部署、Docker、生产配置、常见问题
│
├── ARCHITECTURE.md             # 📄 本文件 - 架构文档
│                              #   内容: 项目结构、模块说明、数据流
│
├── Dockerfile                  # 📄 Docker 镜像配置
│
├── docker-compose.yml          # 📄 Docker Compose 配置
│
├── quick_start.sh              # 📄 快速启动脚本 (Linux/Mac)
│
├── quick_start.bat             # 📄 快速启动脚本 (Windows)
│
├── Makefile                    # 📄 Make 命令配置
│
├── postman_collection.json     # 📄 Postman API 集合
│
├── .gitignore                  # 📄 Git 忽略配置
│
└── output/                     # 📁 输出目录（可选）
    └── （临时输出文件）
```

## 模块详解

### 1️⃣ Parser 模块 (`parser/`)

**职责**: 从 Word 文档中提取和解析 FAQ 数据

#### docx_parser.py

```python
class DocxParser:
    # 初始化与 DOCX 文件
    __init__(docx_path: str)
    
    # 解析文档
    parse() -> List[Dict]
    
    # 支持功能:
    # - 识别问题: "数字." 格式 (如 "29. 糖尿病...")
    # - 提取答案: "答：" 开头的内容
    # - 提取通俗解答: "【通俗解答】" 标记或红色字体
    # - 表格转换: Word 表格 → Markdown 表格
```

**输出示例**:
```python
[
  {
    "id": 29,
    "question": "糖尿病低血糖如何急救？",
    "answer": "遵循"151515"原则：...",
    "simple_answer": "记住"151515"：..."
  }
]
```

#### export_json.py

```python
class JsonExporter:
    # 导出 FAQ 到 JSON
    export(faqs: List[Dict]) -> None
    
    # 从 JSON 加载 FAQ
    @staticmethod
    load(file_path: str) -> List[Dict]
```

### 2️⃣ Vector 模块 (`vector/`)

**职责**: 文本向量化和相似度搜索

#### embedding.py

```python
class EmbeddingModel:
    # 初始化 Embedding 模型
    __init__(model_name: str = "all-MiniLM-L6-v2")
    
    # 编码单个或多个文本
    encode(texts: Union[str, List[str]]) -> np.ndarray
    
    # 批量编码
    encode_batch(texts: List[str], batch_size: int = 32) -> np.ndarray
```

**模型信息**:
- 名称: `all-MiniLM-L6-v2`
- 维度: 384
- 大小: 92 MB
- 支持多语言

#### vector_store.py

```python
class VectorStore:
    # 初始化向量存储
    __init__(embedding_model: EmbeddingModel, index_type: str = "flat")
    
    # 添加 FAQ 并生成向量
    add_faqs(faqs: List[Dict]) -> None
    
    # 语义搜索
    search(query: str, k: int = 5) -> List[Dict]
    
    # 保存索引
    save(save_path: str) -> None
    
    # 加载索引
    @classmethod
    load(load_path: str) -> VectorStore
```

**索引类型**:
- `flat`: 线性搜索，精度高，速度较慢 (推荐 < 100k FAQ)
- `ivf`: 倒排文件，速度快，精度略低 (推荐 > 100k FAQ)

### 3️⃣ API 模块 (`api/`)

**职责**: 提供 REST API 服务接口

#### main.py

```python
# FastAPI 应用
app = FastAPI()

# 端点:
POST   /ask       # 提问查询
GET    /stats     # 统计信息
GET    /faqs      # FAQ 列表
```

**API 数据模型**:
```python
# 请求
class FAQQuery(BaseModel):
    question: str
    k: int = 3

# 响应
class FAQResponse(BaseModel):
    success: bool
    message: Optional[str]
    data: Optional[List[FAQResult]]

class FAQResult(BaseModel):
    id: int
    question: str
    answer: str
    simple_answer: str
    similarity: float
```

## 数据流向

```
┌─────────────┐
│  Word 文档  │
│ faq.docx    │
└──────┬──────┘
       │
       │ (docx_parser.py)
       ↓
┌─────────────────────────────┐
│ 结构化 FAQ 数据              │
│ {id, question, answer, ...} │
└──────┬──────────────────────┘
       │
       │ (export_json.py)
       ↓
┌──────────────┐
│  JSON 文件   │
│ faq.json     │
└──────┬───────┘
       │
       │ (embedding.py)
       ↓
┌────────────────────────────────┐
│ 向量矩阵                       │
│ (n_faqs, 384)                 │
│ 每个问题对应一个 384 维向量    │
└──────┬─────────────────────────┘
       │
       │ (vector_store.py)
       ↓
┌─────────────────┐
│  FAISS 索引     │
│ vector_index    │
└──────┬──────────┘
       │
       │ (main.py - 启动时加载)
       ↓
┌───────────────────────┐
│  FastAPI REST API     │
│  http://localhost:8000│
└────┬──────────────────┘
     │
     │ (查询时)
     ↓
┌──────────────────┐
│  API 客户端      │
│ (test_api.py)    │
└──────────────────┘
```

## 工作流程

### 初始设置

```
1. build_index.py --create-sample
   ↓
2. build_index.py 
   ├─ 解析 faq.docx → faq.json
   ├─ 生成 Embedding
   └─ 构建 FAISS 索引
   ↓
3. python api/main.py
   ├─ 加载向量索引
   └─ 启动 REST API
```

### 查询流程

```
用户查询: "血糖低了怎么办？"
    ↓
FastAPI /ask 端点
    ↓
embedding.py: 将查询转换为向量 (384维)
    ↓
vector_store.py: FAISS 相似度搜索
    ├─ 计算查询向量与所有 FAQ 向量的距离
    ├─ 返回 k 个最近邻
    └─ 转换为相似度分数
    ↓
返回 FAQ 结果:
{
  "question": "糖尿病低血糖如何急救？",
  "answer": "...",
  "similarity": 0.92
}
```

## 类之间的关系

```
DocxParser
    ↓ parse()
    ↓ outputs: List[Dict]
    ↓
JsonExporter --┐
    ↑ export()  │
    │           ↓ load()
    │       List[Dict]
    │           ↓
    └─────── VectorStore
               ↑ add_faqs()
               │
        EmbeddingModel
               ↑ encode_batch()
               │
           FastAPI
            (main.py)
                ↑ 启动时加载 VectorStore
                │
            REST 客户端
          (test_api.py)
```

## 配置参数

### 向量模型参数

| 参数 | 值 | 说明 |
|-----|-----|------|
| 模型 | all-MiniLM-L6-v2 | 轻量级，支持多语言 |
| 维度 | 384 | 向量维度 |
| 批大小 | 32 | 编码时批处理大小 |

### 索引参数

| 参数 | 值 | 说明 |
|-----|-----|------|
| 索引类型 | FlatL2 | 线性搜索 |
| 距离度量 | L2 | 欧几里得距离 |
| K | 5 | 默认返回 5 个结果 |

### API 参数

| 参数 | 值 | 说明 |
|-----|-----|------|
| 主机 | 0.0.0.0 | 所有 IP 可访问 |
| 端口 | 8000 | HTTP 服务端口 |
| Workers | 1 | 工作进程数 |

## 扩展指南

### 使用更好的 Embedding 模型

编辑 `build_index.py`:
```python
# 改为更高质量的模型
embedding_model = EmbeddingModel("all-mpnet-base-v2")
```

### 使用 IVF 索引加速搜索

编辑 `build_index.py`:
```python
# 对大规模数据使用 IVF
vector_store = VectorStore(..., index_type="ivf")
```

### 自定义 FAQ 预处理

编辑 `parser/docx_parser.py`:
```python
def parse(self):
    # 添加自定义逻辑
    pass
```

### 集成其他向量数据库

创建新文件 `vector/weaviate_store.py`:
```python
class WeaviateStore:
    def add_faqs(self, faqs):
        # 实现 Weaviate 集成
        pass
```

## 性能指标

### 吞吐量

| 操作 | 耗时 | 依赖 |
|-----|-----|------|
| 解析 DOCX (100 FAQ) | ~2s | 文件大小 |
| 生成 Embedding (100 FAQ) | ~5s | GPU/CPU |
| 单次查询 | ~50ms | 索引大小 |
| 索引保存/加载 | ~1s | 磁盘速度 |

### 内存占用

| 组件 | 占用 | 备注 |
|-----|-----|------|
| Embedding 模型 | ~380MB | all-MiniLM-L6-v2 |
| 100 FAQ 向量 | ~15MB | 384维 × 100 |
| FAISS 索引 | ~15MB | 相同向量大小 |
| 总计 | ~410MB | 包括其他库 |

---

**更新时间**: 2026-03-06  
**版本**: 1.0.0
