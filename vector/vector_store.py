"""
FAISS 向量数据库模块
用于高效的语义相似度搜索
"""

import json
import pickle
from typing import List, Dict, Any, Optional, Tuple
from pathlib import Path
import numpy as np
import faiss

from .embedding import EmbeddingModel


class VectorStore:
    """FAISS 向量存储"""

    def __init__(
        self,
        embedding_model: Optional[EmbeddingModel] = None,
        embedding_dim: int = 384,
        index_type: str = "flat",
        use_bge_prefix: bool = True
    ):
        """
        初始化向量存储

        Args:
            embedding_model: EmbeddingModel 实例，如果为 None 则自动创建
            embedding_dim: 向量维度
            index_type: 索引类型，"flat" 或 "ivf"
            use_bge_prefix: 是否使用 BGE 的 query: 和 passage: 前缀
        """
        self.embedding_model = embedding_model or EmbeddingModel()
        self.embedding_dim = self.embedding_model.get_embedding_dim()
        self.index_type = index_type
        self.use_bge_prefix = use_bge_prefix

        # 创建 FAISS 索引
        if index_type == "flat":
            self.index = faiss.IndexFlatL2(self.embedding_dim)
        elif index_type == "ivf":
            # 使用 IVF（倒排文件）索引以获得更好的速度
            quantizer = faiss.IndexFlatL2(self.embedding_dim)
            self.index = faiss.IndexIVFFlat(quantizer, self.embedding_dim, 100)
        else:
            raise ValueError(f"不支持的索引类型: {index_type}")

        self.faqs: List[Dict[str, Any]] = []
        self.embeddings: Optional[np.ndarray] = None

    def add_faqs(self, faqs: List[Dict[str, Any]]) -> None:
        """
        添加 FAQ 并生成向量

        Args:
            faqs: FAQ 列表

        Returns:
            None
        """
        self.faqs = faqs

        # 提取问题文本
        questions = [faq["question"] for faq in faqs]

        # 生成向量
        print(f"正在为 {len(questions)} 个问题生成向量...")
        print(f"  使用 BGE 前缀: {'是' if self.use_bge_prefix else '否'}")
        
        if self.use_bge_prefix:
            # 使用 BGE passage 前缀以获得最佳召回质量
            self.embeddings = self.embedding_model.encode_batch_passages(questions)
            print("  前缀: passage: {text}")
        else:
            # 不使用前缀
            self.embeddings = self.embedding_model.encode_batch(questions)
            print("  前缀: 无")

        # 添加到索引
        print("正在添加向量到索引...")
        self.index.add(self.embeddings.astype(np.float32))

        # 对于 IVF 索引，需要 train
        if self.index_type == "ivf" and not self.index.is_trained:
            self.index.train(self.embeddings.astype(np.float32))

        print(f"✓ 已添加 {len(faqs)} 个 FAQ 到向量库")

    def search(
        self,
        query: str,
        k: int = 5,
        threshold: float = 0.0
    ) -> List[Dict[str, Any]]:
        """
        语义搜索相同的 FAQ

        Args:
            query: 查询文本
            k: 返回结果数量
            threshold: 相似度阈值（L2距离），较小表示更相似

        Returns:
            相似的 FAQ 列表，按相似度排序
        """
        if not self.faqs or self.embeddings is None:
            raise RuntimeError("向量库是空的，请先调用 add_faqs 方法")

        # 编码查询
        if self.use_bge_prefix:
            # 使用 BGE query 前缀以获得最佳召回质量
            query_embedding = self.embedding_model.encode_queries(query)
        else:
            # 不使用前缀
            query_embedding = self.embedding_model.encode(query)

        # 搜索
        distances, indices = self.index.search(
            query_embedding.astype(np.float32).reshape(1, -1),
            min(k, len(self.faqs))
        )

        # 构建结果
        results = []
        for distance, idx in zip(distances[0], indices[0]):
            if 0 <= idx < len(self.faqs):
                # L2 距离转换为相似度（归一化）
                similarity = 1 / (1 + distance)

                result = {
                    **self.faqs[idx],
                    "similarity": float(similarity),
                    "distance": float(distance)
                }
                results.append(result)

        return results

    def save(self, save_path: str) -> None:
        """
        保存向量索引和数据

        Args:
            save_path: 保存路径 (不包括扩展名)

        Returns:
            None
        """
        save_path = Path(save_path)
        save_path.parent.mkdir(parents=True, exist_ok=True)

        # 保存 FAISS 索引
        index_file = str(save_path) + ".index"
        faiss.write_index(self.index, index_file)

        # 保存 FAQ 数据
        data = {
            "faqs": self.faqs,
            "embeddings": self.embeddings,
            "index_type": self.index_type,
            "embedding_dim": self.embedding_dim,
            "use_bge_prefix": self.use_bge_prefix
        }

        data_file = str(save_path) + ".pkl"
        with open(data_file, "wb") as f:
            pickle.dump(data, f)

        print(f"✓ 已保存向量索引到 {index_file}")
        print(f"✓ 已保存 FAQ 数据到 {data_file}")
        print(f"  BGE前缀: {'启用' if self.use_bge_prefix else '禁用'}")

    @classmethod
    def load(
        cls,
        load_path: str,
        embedding_model: Optional[EmbeddingModel] = None
    ) -> "VectorStore":
        """
        加载保存的向量索引和数据

        Args:
            load_path: 加载路径 (不包括扩展名)
            embedding_model: EmbeddingModel 实例

        Returns:
            VectorStore 实例
        """
        load_path = Path(load_path)

        # 加载数据
        data_file = str(load_path) + ".pkl"
        with open(data_file, "rb") as f:
            data = pickle.load(f)

        # 加载索引
        index_file = str(load_path) + ".index"
        index = faiss.read_index(index_file)

        # 获取 use_bge_prefix 设置（向后兼容）
        use_bge_prefix = data.get("use_bge_prefix", True)

        # 创建 VectorStore 实例
        store = cls(
            embedding_model=embedding_model,
            embedding_dim=data["embedding_dim"],
            index_type=data["index_type"],
            use_bge_prefix=use_bge_prefix
        )
        store.index = index
        store.faqs = data["faqs"]
        store.embeddings = data["embeddings"]

        print(f"✓ 已加载向量索引 (包含 {len(store.faqs)} 个 FAQ)")
        print(f"  BGE前缀: {'启用' if store.use_bge_prefix else '禁用'}")
        return store


# 示例用法
if __name__ == "__main__":
    # 示例 FAQ 数据
    sample_faqs = [
        {
            "id": 29,
            "question": "糖尿病低血糖如何急救？",
            "answer": "遵循\"151515\"原则...",
            "simple_answer": "记住\"151515\"..."
        },
        {
            "id": 30,
            "question": "血糖监测的频率是多少？",
            "answer": "血糖监测频率取决于...",
            "simple_answer": "一般每天监测 4 次..."
        },
        {
            "id": 31,
            "question": "如何预防低血糖？",
            "answer": "预防低血糖的方法...",
            "simple_answer": "定时进食，避免过度运动..."
        }
    ]

    # 创建向量存储
    print("=== 创建向量存储 ===")
    store = VectorStore()
    store.add_faqs(sample_faqs)

    # 搜索
    print("\n=== 搜索示例 ===")
    query = "血糖低了怎么办？"
    print(f"查询: {query}\n")

    results = store.search(query, k=3)
    for i, result in enumerate(results, 1):
        print(f"结果 {i}:")
        print(f"  问题: {result['question']}")
        print(f"  相似度: {result['similarity']:.4f}")
        print(f"  答案预览: {result['answer'][:50]}...")
        print()

    # 保存和加载
    print("=== 保存和加载 ===")
    store.save("output/vector_index")

    print("\n加载向量库...")
    loaded_store = VectorStore.load("output/vector_index")

    print("\n再次搜索...")
    results2 = loaded_store.search(query, k=2)
    print(f"查询: {query}")
    for result in results2:
        print(f"  问题: {result['question']} (相似度: {result['similarity']:.4f})")
