"""
向量 Embedding 模块
使用 sentence-transformers 生成问题向量
"""

from typing import List, Union
import numpy as np
from sentence_transformers import SentenceTransformer

import torch


class EmbeddingModel:

    def __init__(self, model_name="BAAI/bge-base-zh"):

        device = "cuda" if torch.cuda.is_available() else "cpu"

        self.model = SentenceTransformer(
            model_name,
            device=device
        )

        self.embedding_dim = self.model.get_sentence_embedding_dimension()

        print(f"✓ 模型: {model_name}")
        print(f"✓ 维度: {self.embedding_dim}")
        print(f"✓ 设备: {device}")

    def encode(self, texts: Union[str, List[str]]) -> np.ndarray:
        """
        将文本编码为向量

        Args:
            texts: 单个文本字符串或文本列表

        Returns:
            np.ndarray: 向量或向量列表
                       单个输入返回形状为 (embedding_dim,) 的数组
                       多个输入返回形状为 (n_texts, embedding_dim) 的数组
        """
        if isinstance(texts, str):
            texts = [texts]

        embeddings = self.model.encode(texts, show_progress_bar=False)
        return embeddings

    def encode_queries(self, queries: Union[str, List[str]]) -> np.ndarray:
        """
        编码查询文本（使用 BGE query 前缀）

        Args:
            queries: 查询文本，字符串或列表

        Returns:
            np.ndarray: 查询向量
        """
        if isinstance(queries, str):
            queries = [queries]

        # BGE 模型要求查询使用 "query: " 前缀
        queries_with_prefix = [f"query: {q}" for q in queries]
        embeddings = self.model.encode(queries_with_prefix, show_progress_bar=False)
        return embeddings

    def encode_passages(self, passages: Union[str, List[str]]) -> np.ndarray:
        """
        编码文档/段落文本（使用 BGE passage 前缀）

        Args:
            passages: 文档/段落文本，字符串或列表

        Returns:
            np.ndarray: 文档向量
        """
        if isinstance(passages, str):
            passages = [passages]

        # BGE 模型要求文档使用 "passage: " 前缀
        passages_with_prefix = [f"passage: {p}" for p in passages]
        embeddings = self.model.encode(passages_with_prefix, show_progress_bar=False)
        return embeddings

    def encode_batch_passages(self, passages: List[str], batch_size: int = 32, show_progress: bool = True) -> np.ndarray:
        """
        批量编码文档文本（使用 BGE passage 前缀）

        Args:
            passages: 文档/段落文本列表
            batch_size: 批次大小
            show_progress: 是否显示进度条

        Returns:
            np.ndarray: 向量矩阵
        """
        # BGE 模型要求文档使用 "passage: " 前缀
        passages_with_prefix = [f"passage: {p}" for p in passages]
        embeddings = self.model.encode(
            passages_with_prefix,
            batch_size=batch_size,
            show_progress_bar=show_progress
        )
        return embeddings

    def encode_batch(
        self,
        texts: List[str],
        batch_size: int = 32,
        show_progress: bool = True
    ) -> np.ndarray:
        """
        批量编码文本为向量

        Args:
            texts: 文本列表
            batch_size: 批次大小
            show_progress: 是否显示进度条

        Returns:
            np.ndarray: 向量矩阵，形状为 (n_texts, embedding_dim)
        """
        embeddings = self.model.encode(
            texts,
            batch_size=batch_size,
            show_progress_bar=show_progress
        )
        return embeddings

    def get_embedding_dim(self) -> int:
        """获取向量维度"""
        return self.embedding_dim


# 示例用法
if __name__ == "__main__":
    # 初始化模型
    embedding_model = EmbeddingModel()

    # 示例文本
    questions = [
        "糖尿病低血糖如何急救？",
        "血糖监测的频率是多少？",
        "如何预防低血糖？"
    ]

    # 单个编码
    print("\n=== 单个编码示例 ===")
    single_embedding = embedding_model.encode(questions[0])
    print(f"问题: {questions[0]}")
    print(f"向量维度: {single_embedding.shape}")
    print(f"向量值 (前 10 个): {single_embedding[:10]}")

    # 批量编码
    print("\n=== 批量编码示例 ===")
    embeddings = embedding_model.encode_batch(questions)
    print(f"共编码 {len(questions)} 个问题")
    print(f"向量矩阵形状: {embeddings.shape}")

    # 计算相似度示例
    print("\n=== 相似度示例 ===")
    from sklearn.metrics.pairwise import cosine_similarity

    similarities = cosine_similarity(embeddings)
    print("问题相似度矩阵:")
    for i, q1 in enumerate(questions):
        for j, q2 in enumerate(questions):
            if i < j:
                print(f"'{q1}' <-> '{q2}': {similarities[i][j]:.4f}")
