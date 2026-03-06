# 医学问答知识库系统

基于语义搜索的医学 FAQ 知识库，将 Word 文档中的 FAQ 自动转换为可供 AI 检索的向量数据库。

## 系统架构

```
DOCX 文档
   ↓
DOCX 解析 (docx_parser.py)
   ↓
JSON 导出 (export_json.py)
   ↓
Embedding 向量生成 (embedding.py)
   ↓
FAISS 向量数据库 (vector_store.py)
   ↓
FastAPI REST 接口 (main.py)
```

## 功能特性

- ✅ **自动解析 Word 文档**: 支持 FAQ 的智能识别和提取
- ✅ **表格支持**: 将 Word 表格自动转换为 Markdown 格式
- ✅ **结构化数据**: 提取问题、标准答案、通俗解答
- ✅ **语义搜索**: 基于 FAISS 的高效向量相似度搜索
- ✅ **REST API**: FastAPI 提供完整的 Web 服务接口
- ✅ **离线推理**: 使用本地模型，无需 API 调用

## 项目结构

```
diab_rag/
├── data/                  # 数据文件目录
│   ├── faq.docx          # 输入 Word 文档
│   ├── faq.json          # 解析后的 JSON 数据
│   ├── vector_index.index # FAISS 向量索引
│   └── vector_index.pkl   # FAQ 和 Embedding 数据
│
├── parser/               # 文档解析模块
│   ├── docx_parser.py   # Word 文档解析
│   └── export_json.py   # JSON 导出
│
├── vector/              # 向量相关模块
│   ├── embedding.py     # Embedding 向量生成
│   └── vector_store.py  # FAISS 向量存储
│
├── api/                 # API 接口
│   └── main.py         # FastAPI 应用
│
├── build_index.py       # 构建索引脚本
├── requirements.txt     # 项目依赖
├── README.md           # 本文件
└── .gitignore          # Git 忽略配置
```

## 安装与配置

### 1. 克隆或创建项目

```bash
cd diab_rag
```

### 2. 创建 Python 虚拟环境

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. 安装依赖

```bash
pip install -r requirements.txt
```

**首次安装提示**:
- `sentence-transformers` 会自动下载预训练模型（约 92MB）
- `torch` 体积较大，首次安装可能需要几分钟

## 快速开始

### 第一步: 创建示例数据（可选）

创建示例 DOCX 文件进行测试:

```bash
python build_index.py --create-sample --preview
```

效果:
- 自动创建 `data/faq.docx` 示例文件
- 显示解析后的 FAQ 预览

### 第二步: 构建向量索引

从 DOCX 文件构建完整的向量索引:

```bash
python build_index.py
```

处理流程:
1. ✓ 解析 DOCX 文件
2. ✓ 导出为 JSON (`data/faq.json`)
3. ✓ 生成向量嵌入
4. ✓ 建立 FAISS 索引 (`data/vector_index.index`)

输出示例:
```
============================================================
医学 FAQ 知识库 - 向量索引构建
============================================================

[1/4] 正在解析 DOCX 文件...
      输入文件: data/faq.docx
      ✓ 成功解析 100 个 FAQ

[2/4] 正在导出为 JSON...
      输出文件: data/faq.json
      ✓ 已导出 100 个 FAQ 到 data/faq.json

[3/4] 正在生成向量嵌入...
      模型: all-MiniLM-L6-v2
      ✓ 向量维度: 384

[4/4] 正在构建 FAISS 索引...
      索引类型: FlatL2
      ✓ 已添加 100 个 FAQ 到向量库
      ✓ 索引已保存

============================================================
✓ 索引构建完成！
============================================================
```

### 第三步: 启动 API 服务

```bash
python api/main.py
```

服务启动后:
- **API 文档**: http://localhost:8000/docs
- **Redoc 文档**: http://localhost:8000/redoc
- **API 端点**: 见下一节

## API 接口文档

### 1. 提问查询

**端点**: `POST /ask`

**请求示例**:
```bash
curl -X POST "http://localhost:8000/ask" \
  -H "Content-Type: application/json" \
  -d '{
    "question": "血糖低了怎么办？",
    "k": 3
  }'
```

**请求参数**:
| 参数 | 类型 | 必需 | 默认值 | 说明 |
|-----|------|------|-------|------|
| `question` | string | ✓ | - | 用户提问 |
| `k` | integer | | 3 | 返回的相关 FAQ 数量 (1-20) |

**响应示例**:
```json
{
  "success": true,
  "message": "找到 3 个相关 FAQ",
  "data": [
    {
      "id": 29,
      "question": "糖尿病低血糖如何急救？",
      "answer": "遵循\"151515\"原则：...",
      "simple_answer": "记住\"151515\"：...",
      "similarity": 0.9234
    },
    {
      "id": 30,
      "question": "如何预防低血糖？",
      "answer": "预防低血糖的方法：...",
      "simple_answer": "定时进食，避免过度运动...",
      "similarity": 0.8456
    }
  ]
}
```

**解释**:
- `similarity`: 相似度分数 (0-1)，越接近 1 表示相关性越强
- `data[0]`: 最相关的 FAQ

### 2. 获取知识库统计

**端点**: `GET /stats`

**示例**:
```bash
curl http://localhost:8000/stats
```

**响应**:
```json
{
  "total_faqs": 100,
  "embedding_dim": 384,
  "index_type": "flat"
}
```

### 3. 列表查询 FAQ（分页）

**端点**: `GET /faqs`

**参数**:
| 参数 | 类型 | 默认值 | 说明 |
|-----|------|-------|------|
| `skip` | integer | 0 | 跳过记录数 |
| `limit` | integer | 10 | 返回记录数 |

**示例**:
```bash
curl "http://localhost:8000/faqs?skip=0&limit=5"
```

## 使用示例

### Python 集成示例

```python
from parser.docx_parser import DocxParser
from parser.export_json import JsonExporter
from vector.vector_store import VectorStore

# 1. 解析 DOCX
parser = DocxParser("data/faq.docx")
faqs = parser.parse()

# 2. 导出 JSON
exporter = JsonExporter("data/faq.json")
exporter.export(faqs)

# 3. 加载向量库
vector_store = VectorStore.load("data/vector_index")

# 4. 进行搜索
query = "血糖低了怎么办？"
results = vector_store.search(query, k=5)

for result in results:
    print(f"问题: {result['question']}")
    print(f"相似度: {result['similarity']:.4f}")
    print(f"答案: {result['simple_answer']}\n")
```

### REST API 调用示例（Python）

```python
import requests

# 发送查询
response = requests.post(
    "http://localhost:8000/ask",
    json={
        "question": "血糖低了怎么办？",
        "k": 3
    }
)

# 解析响应
result = response.json()
if result["success"]:
    for faq in result["data"]:
        print(f"Q: {faq['question']}")
        print(f"A: {faq['simple_answer']}")
```

### REST API 调用示例（JavaScript/Node.js）

```javascript
const query = "血糖低了怎么办？";
const response = await fetch("http://localhost:8000/ask", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({ question: query, k: 3 })
});

const result = await response.json();
result.data.forEach(faq => {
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
