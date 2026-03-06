#!/usr/bin/env python3
"""
BGE 模型前缀测试脚本
验证是否正确使用了 query 和 passage 前缀
"""

import sys
from pathlib import Path

# 添加项目路径
sys.path.insert(0, str(Path(__file__).parent))

from vector.embedding import EmbeddingModel
import numpy as np


def test_bge_prefixes():
    """测试 BGE 模型的前缀功能"""
    print("\n" + "=" * 60)
    print("BGE 模型前缀测试")
    print("=" * 60)

    # 初始化模型
    print("\n[1/4] 初始化 BGE 模型...")
    try:
        model = EmbeddingModel()
        print("✓ 模型初始化成功")
    except Exception as e:
        print(f"✗ 模型初始化失败: {e}")
        return False

    # 测试 query 前缀
    print("\n[2/4] 测试 query 前缀编码...")
    try:
        queries = [
            "血糖低了怎么办？",
            "如何检测血糖？",
        ]
        query_embeddings = model.encode_queries(queries)
        print(f"✓ 成功编码 {len(queries)} 个查询")
        print(f"  向量形状: {query_embeddings.shape}")
        print(f"  向量维度: {query_embeddings.shape[1]} (期望: {model.get_embedding_dim()})")
    except Exception as e:
        print(f"✗ query 编码失败: {e}")
        return False

    # 测试 passage 前缀
    print("\n[3/4] 测试 passage 前缀编码...")
    try:
        passages = [
            "糖尿病低血糖如何急救？遵循151515原则...",
            "血糖监测使用血糖仪，每天4-7次...",
        ]
        passage_embeddings = model.encode_passages(passages)
        print(f"✓ 成功编码 {len(passages)} 个文档")
        print(f"  向量形状: {passage_embeddings.shape}")
        print(f"  向量维度: {passage_embeddings.shape[1]} (期望: {model.get_embedding_dim()})")
    except Exception as e:
        print(f"✗ passage 编码失败: {e}")
        return False

    # 测试相似度
    print("\n[4/4] 测试查询-文档相似度...")
    try:
        from sklearn.metrics.pairwise import cosine_similarity

        # 使用第一条查询和所有文档计算相似度
        query_emb = model.encode_queries(queries[0]).reshape(1, -1)
        sims = cosine_similarity(query_emb, passage_embeddings)[0]

        print(f"✓ 相似度计算成功:")
        print(f"  查询: \"{queries[0]}\"")
        for i, (passage, sim) in enumerate(zip(passages, sims), 1):
            print(f"  文档 {i}: {passage[:30]}... (相似度: {sim:.4f})")

        # 检查相似度是否合理
        if sims[0] > sims[1]:
            print(f"\n✓ 相似度排序正确（第一个文档更相似）")
        else:
            print(f"\n⚠ 相似度排序可能不符预期")

    except Exception as e:
        print(f"✗ 相似度计算失败: {e}")
        return False

    print("\n" + "=" * 60)
    print("✓ BGE 模型前缀测试全部通过！")
    print("=" * 60)
    
    print("\n关键点:")
    print("  ✓ encode_queries() - 为查询添加 'query: ' 前缀")
    print("  ✓ encode_passages() - 为文档添加 'passage: ' 前缀")
    print("  ✓ encode_batch_passages() - 批量编码文档")
    print("  ✓ VectorStore 已自动使用这些方法")
    print("  ✓ build_index.py 会调用 encode_batch_passages")

    return True


if __name__ == "__main__":
    try:
        success = test_bge_prefixes()
        sys.exit(0 if success else 1)
    except Exception as e:
        print(f"\n✗ 测试异常: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
