# 配置与部署指南

## 目录

1. [本地开发环境配置](#本地开发环境配置)
2. [Docker 部署](#docker-部署)
3. [生产环境配置](#生产环境配置)
4. [常见问题](#常见问题)

## 本地开发环境配置

### 系统需求

- Python 3.10+ 
- pip 或 conda
- 4GB+ 内存（用于向量计算）
- 2GB+ 磁盘空间（用于模型和数据）

### 步骤 1: 克隆或下载项目

```bash
cd diab_rag
```

### 步骤 2: 创建虚拟环境

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 步骤 3: 安装依赖

```bash
pip install -r requirements.txt
```

**首次安装时间**: 
- 网络良好: 5-10 分钟
- 网络不佳: 15-30 分钟

**磁盘占用**:
- 依赖库: ~1.5GB
- 预训练模型: ~92MB
- 总计: ~1.6GB

### 步骤 4: 验证安装

```bash
python -c "import sentence_transformers; import faiss; print('✓ 安装成功')"
```

## 快速启动

### 方式 1: 自动化脚本（推荐）

**Windows:**
```bash
quick_start.bat
```

**macOS/Linux:**
```bash
bash quick_start.sh
```

脚本会自动执行：
1. 创建虚拟环境
2. 安装依赖
3. 创建示例数据
4. 构建向量索引
5. 启动 API 服务

### 方式 2: 手动操作

```bash
# 创建示例 DOCX 文件
python build_index.py --create-sample

# 构建向量索引
python build_index.py --preview

# 启动 API 服务
python api/main.py
```

### 方式 3: 使用 Make

```bash
make quick-start
```

## Docker 部署

### 前置条件

- 已安装 Docker
- 已安装 Docker Compose（可选）

### 方式 1: Docker 直接运行

```bash
# 构建镜像
docker build -t medical-faq-rag:latest .

# 运行容器
docker run -p 8000:8000 \
  -v $(pwd)/data:/app/data \
  medical-faq-rag:latest
```

**Windows PowerShell:**
```powershell
docker run -p 8000:8000 `
  -v ${PWD}/data:/app/data `
  medical-faq-rag:latest
```

### 方式 2: Docker Compose（推荐）

```bash
# 启动服务
docker-compose up -d

# 查看日志
docker-compose logs -f api

# 停止服务
docker-compose down
```

### 手动构建索引（Docker）

```bash
# 使用 profiles 运行 build-index 服务
docker-compose run --rm build-index
```

## 生产环境配置

### 使用 Gunicorn + Nginx

**安装 Gunicorn:**
```bash
pip install gunicorn
```

**启动应用:**
```bash
gunicorn -w 4 -b 0.0.0.0:8000 api.main:app
```

**Nginx 配置** (`/etc/nginx/sites-available/medical-faq-rag`):
```nginx
upstream api {
    server 127.0.0.1:8000;
}

server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://api;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }

    # API 文档
    location /docs {
        proxy_pass http://api/docs;
    }
}
```

### 使用 Systemd 服务（Linux）

创建 `/etc/systemd/system/medical-faq-rag.service`:
```ini
[Unit]
Description=Medical FAQ RAG API
After=network.target

[Service]
Type=notify
User=www-data
WorkingDirectory=/path/to/diab_rag
Environment="PATH=/path/to/diab_rag/venv/bin"
ExecStart=/path/to/diab_rag/venv/bin/gunicorn \
    -w 4 -b 127.0.0.1:8000 api.main:app
Restart=on-failure

[Install]
WantedBy=multi-user.target
```

启动服务：
```bash
systemctl daemon-reload
systemctl start medical-faq-rag
systemctl enable medical-faq-rag
```

### 环境变量配置

创建 `.env` 文件：
```env
# 日志级别: DEBUG, INFO, WARNING, ERROR
LOG_LEVEL=INFO

# 索引路径
INDEX_PATH=data/vector_index

# API 端口
API_PORT=8000

# 最大 workers
MAX_WORKERS=4
```

在 `api/main.py` 中读取：
```python
import os
from dotenv import load_dotenv

load_dotenv()

API_PORT = int(os.getenv("API_PORT", 8000))
```

## 性能优化

### 1. 使用 IVF 索引

对于大规模数据（10000+ FAQ），使用 IVF 索引：

编辑 `build_index.py`:
```python
vector_store = VectorStore(
    embedding_model=embedding_model,
    index_type="ivf"  # 改为 ivf
)
```

### 2. 增加 API Workers

使用 `uvicorn` 多进程：
```bash
uvicorn api.main:app --workers 8 --host 0.0.0.0 --port 8000
```

或使用 Gunicorn：
```bash
gunicorn -w 8 -b 0.0.0.0:8000 api.main:app
```

### 3. 使用 GPU 加速

安装 GPU 版本的 PyTorch（如果可用）：
```bash
# CUDA 11.8
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```

### 4. 缓存优化

在请求应用中添加缓存：
```python
from functools import lru_cache

@lru_cache(maxsize=1000)
def cached_search(query: str, k: int):
    return vector_store.search(query, k)
```

## 常见问题

### Q1: 模型下载很慢怎么办？

**A:** 手动下载完成后放在缓存目录：

```python
# 只下载一次
from sentence_transformers import SentenceTransformer

model = SentenceTransformer('all-MiniLM-L6-v2')
# 模型会被自动缓存到 ~/.cache/huggingface/
```

### Q2: GPU 内存不足？

**A:** 使用 CPU 或减小批次大小：

```python
# 在 embedding.py 中
embeddings = self.model.encode(
    texts,
    batch_size=8,  # 减小批次
    show_progress_bar=True,
    device='cpu'   # 用 CPU
)
```

### Q3: 索引构建失败？

**A:** 检查硬盘空间和内存：

```bash
# 检查硬盘空间
df -h

# 检查内存
free -h  # Linux
wmic OS get TotalVisibleMemorySize  # Windows
```

### Q4: API 响应缓慢？

**A:** 查看日志并检查：

```bash
# 查看 API 性能
python api/main.py --log-level debug

# 使用 curl 测试延迟
time curl http://localhost:8000/stats
```

## 监控和日志

### 启用详细日志

```python
# 在 api/main.py 中
import logging

logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
```

### 使用日志文件

```bash
# 重定向输出到日志文件
python api/main.py > api.log 2>&1 &
```

## 备份和恢复

### 备份向量索引

```bash
# 备份重要文件
tar -czf backup_$(date +%Y%m%d).tar.gz \
  data/vector_index.* \
  data/faq.json
```

### 恢复

```bash
tar -xzf backup_20240306.tar.gz
```

## 更新和维护

### 更新依赖

```bash
pip install --upgrade -r requirements.txt
```

### 更新模型

更新使用的 embedding 模型：

```python
# 在 build_index.py 中修改模型名称
embedding_model = EmbeddingModel(
    model_name="all-mpnet-base-v2"  # 更新为新模型
)
```

然后重新构建索引：
```bash
python build_index.py
```

---

**最后更新**: 2026-03-06  
**版本**: 1.0.0
