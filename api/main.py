"""
FastAPI 问答接口
提供 REST API 进行医学 FAQ 查询
"""

import sys
from pathlib import Path
from typing import List, Optional

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn

# 添加项目路径
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from vector.vector_store import VectorStore
from parser.export_json import JsonExporter
from config_manager import ConfigManager


# ============ 数据模型 ============

class FAQQuery(BaseModel):
    """FAQ 查询请求"""

    question: str
    k: int = 3  # 返回结果数量


class FAQResult(BaseModel):
    """FAQ 搜索结果"""

    id: int
    question: str
    answer: str
    simple_answer: str
    similarity: float


class FAQResponse(BaseModel):
    """API 响应"""

    success: bool
    message: Optional[str] = None
    data: Optional[List[FAQResult]] = None


# ============ 初始化 FastAPI ============

app = FastAPI(
    title="医学 FAQ 知识库",
    description="基于语义搜索的医学问答系统",
    version="1.0.0"
)

# 添加 CORS 支持（允许跨域请求）
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 全局向量存储实例
vector_store: Optional[VectorStore] = None


def init_vector_store(index_path: str = "data/vector_index") -> None:
    """
    初始化向量存储

    Args:
        index_path: 向量索引路径
    """
    global vector_store

    try:
        print(f"正在加载向量索引: {index_path}")
        
        # 加载配置
        config = ConfigManager()
        use_bge_prefix = config.get("use_bge_prefix", True)
        
        print(f"配置:")
        print(f"  • 模型: {config.get('model_name')}")
        print(f"  • BGE前缀: {'启用' if use_bge_prefix else '禁用'}")
        
        # 加载向量存储（会自动从文件中读取use_bge_prefix设置）
        vector_store = VectorStore.load(index_path)
        
        print("✓ 向量索引加载成功")
        print(f"  • FAQ 数量: {len(vector_store.faqs)}")
        print(f"  • 向量维度: {vector_store.embedding_dim}")
        print(f"  • 索引类型: {vector_store.index_type}")
        print(f"  • BGE前缀模式: {'启用' if vector_store.use_bge_prefix else '禁用'}")
        
    except Exception as e:
        print(f"✗ 加载向量索引失败: {e}")
        print("提示: 请先运行 build_index.py 构建向量索引")
        print("     python build_index.py --create-sample")
        print("     python build_index.py")


# ============ API 端点 ============

@app.on_event("startup")
async def startup_event():
    """应用启动事件"""
    init_vector_store()


@app.get("/")
async def root():
    """根端点 - 提供前端页面"""
    frontend_path = Path(__file__).parent / "frontend.html"
    if frontend_path.exists():
        return FileResponse(frontend_path, media_type="text/html; charset=utf-8")
    else:
        return {
            "message": "欢迎使用医学 FAQ 知识库",
            "api": "/docs",
            "endpoints": [
                "POST /ask - 提问",
                "GET /stats - 统计信息",
                "GET /faqs - FAQ 列表"
            ],
            "frontend": "访问 http://localhost:8000/ 使用前端"
        }


@app.post("/ask", response_model=FAQResponse)
async def ask_question(query: FAQQuery) -> FAQResponse:
    """
    提问并获取最相关的 FAQ

    Args:
        query: 查询对象

    Returns:
        包含相关 FAQ 的响应
    """
    if vector_store is None:
        raise HTTPException(
            status_code=500,
            detail="向量存储未初始化，请重启服务"
        )

    if not query.question.strip():
        raise HTTPException(
            status_code=400,
            detail="问题不能为空"
        )

    if query.k <= 0 or query.k > 20:
        raise HTTPException(
            status_code=400,
            detail="k 必须在 1-20 之间"
        )

    try:
        # 搜索相关 FAQ
        results = vector_store.search(query.question, k=query.k)

        # 转换为响应格式
        faq_results = [
            FAQResult(
                id=result["id"],
                question=result["question"],
                answer=result["answer"],
                simple_answer=result["simple_answer"],
                similarity=result["similarity"]
            )
            for result in results
        ]

        return FAQResponse(
            success=True,
            message=f"找到 {len(faq_results)} 个相关 FAQ",
            data=faq_results
        )

    except Exception as e:
        print(f"错误: {e}")
        raise HTTPException(
            status_code=500,
            detail=f"搜索失败: {str(e)}"
        )


@app.get("/stats")
async def get_stats():
    """获取知识库统计信息"""
    if vector_store is None:
        raise HTTPException(
            status_code=500,
            detail="向量存储未初始化"
        )

    config = ConfigManager()
    
    return {
        "total_faqs": len(vector_store.faqs),
        "embedding_dim": vector_store.embedding_dim,
        "index_type": vector_store.index_type,
        "model_name": config.get("model_name", "BAAI/bge-base-zh"),
        "use_bge_prefix": vector_store.use_bge_prefix,
        "bge_prefix_status": "启用" if vector_store.use_bge_prefix else "禁用"
    }


@app.get("/faqs")
async def list_faqs(skip: int = 0, limit: int = 10):
    """
    获取 FAQ 列表（分页）

    Args:
        skip: 跳过的记录数
        limit: 返回的记录数

    Returns:
        FAQ 列表
    """
    if vector_store is None:
        raise HTTPException(
            status_code=500,
            detail="向量存储未初始化"
        )

    faqs = vector_store.faqs[skip:skip + limit]
    return {
        "total": len(vector_store.faqs),
        "skip": skip,
        "limit": limit,
        "faqs": faqs
    }


# ============ 辅助函数 ============

def load_faqs_from_json(json_path: str) -> bool:
    """
    从 JSON 文件加载 FAQ 并建立向量索引

    Args:
        json_path: JSON 文件路径

    Returns:
        是否成功
    """
    try:
        faqs = JsonExporter.load(json_path)
        init_vector_store()  # 尝试从已存在的索引加载
        return True
    except Exception as e:
        print(f"加载失败: {e}")
        return False


# ============ 主函数 ============

if __name__ == "__main__":
    # 启动 FastAPI 服务器
    print("\n" + "="*60)
    print("启动医学 FAQ 知识库服务器...")
    print("="*60)
    print("\n📱 前端页面: http://localhost:8000")
    print("📚 API 文档: http://localhost:8000/docs")
    print("📖 Redoc 文档: http://localhost:8000/redoc")
    print("\n按 CTRL+C 停止服务器")
    print("="*60 + "\n")

    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8001,
        log_level="info"
    )
