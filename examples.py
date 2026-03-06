"""
完整使用示例
演示如何使用医学 FAQ 知识库系统
"""

import sys
from pathlib import Path

# 添加项目路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from parser.docx_parser import DocxParser
from parser.export_json import JsonExporter
from vector.embedding import EmbeddingModel
from vector.vector_store import VectorStore


def example_1_parse_docx():
    """示例 1: 解析 DOCX 文件"""
    print("\n" + "=" * 60)
    print("示例 1: 解析 DOCX 文件")
    print("=" * 60)

    try:
        parser = DocxParser("data/faq.docx")
        faqs = parser.parse()

        print(f"\n✓ 成功解析 {len(faqs)} 个 FAQ\n")

        # 显示前 2 个
        for i, faq in enumerate(faqs[:2], 1):
            print(f"--- FAQ {i} (ID: {faq['id']}) ---")
            print(f"问题: {faq['question']}")
            print(f"答案: {faq['answer'][:80]}...")
            print(f"通俗解答: {faq['simple_answer'][:80]}...")
            print()

    except FileNotFoundError:
        print("✗ 错误: data/faq.docx 不存在")
        print("  请先运行: python build_index.py --create-sample")


def example_2_export_json():
    """示例 2: 导出为 JSON"""
    print("\n" + "=" * 60)
    print("示例 2: 导出为 JSON")
    print("=" * 60)

    # 样本数据
    sample_faqs = [
        {
            "id": 1,
            "question": "糖尿病是什么？",
            "answer": "糖尿病是一种慢性代谢性疾病...",
            "simple_answer": "简单说，糖尿病是血糖升高的疾病..."
        },
        {
            "id": 2,
            "question": "如何监测血糖？",
            "answer": "使用血糖仪进行监测...",
            "simple_answer": "用血糖仪扎手指测血糖..."
        }
    ]

    exporter = JsonExporter("output/sample_faq.json")
    exporter.export(sample_faqs)

    # 加载验证
    loaded = JsonExporter.load("output/sample_faq.json")
    print(f"\n✓ 已导出并验证加载 {len(loaded)} 个 FAQ")


def example_3_embedding():
    """示例 3: 生成 Embedding 向量"""
    print("\n" + "=" * 60)
    print("示例 3: 生成 Embedding 向量")
    print("=" * 60)

    # 初始化模型
    print("\n加载 Embedding 模型...")
    embedding_model = EmbeddingModel()

    # 示例问题
    questions = [
        "糖尿病低血糖如何急救？",
        "血糖监测的频率是多少？",
        "如何预防低血糖？"
    ]

    # 生成向量（使用 BGE model，需要使用 passage 前缀）
    print(f"\n为 {len(questions)} 个问题生成向量...")
    embeddings = embedding_model.encode_batch_passages(questions)

    print(f"✓ 向量维度: {embeddings.shape}")
    print(f"  向量矩阵形状: ({len(questions)}, {embedding_model.get_embedding_dim()})")

    # 计算相似度
    print("\n计算问题相似度...")
    from sklearn.metrics.pairwise import cosine_similarity

    similarities = cosine_similarity(embeddings)
    print("\n相似度矩阵:")
    for i, q1 in enumerate(questions):
        for j, q2 in enumerate(questions):
            if i < j:
                sim = similarities[i][j]
                print(f"  '{q1[:15]}...' <-> '{q2[:15]}...': {sim:.4f}")


def example_4_vector_search():
    """示例 4: 向量搜索"""
    print("\n" + "=" * 60)
    print("示例 4: 向量搜索")
    print("=" * 60)

    # 检查索引是否存在
    index_path = Path("data/vector_index.index")
    if not index_path.exists():
        print("✗ 向量索引不存在")
        print("  请先运行: python build_index.py")
        return

    # 加载向量库
    print("\n加载向量库...")
    vector_store = VectorStore.load("data/vector_index")

    # 搜索示例
    queries = [
        "血糖低了怎么办？",
        "如何检测血糖？",
        "糖尿病饮食注意什么？"
    ]

    for query in queries:
        print(f"\n【查询】: {query}")
        results = vector_store.search(query, k=3)

        if results:
            for i, result in enumerate(results, 1):
                print(f"  结果 {i}: {result['question']}")
                print(f"    相似度: {result['similarity']:.4f}")
                print(f"    答案: {result['answer'][:60]}...")
        else:
            print("  未找到相关结果")


def example_5_api_usage():
    """示例 5: API 调用演示"""
    print("\n" + "=" * 60)
    print("示例 5: REST API 调用演示")
    print("=" * 60)

    print("""
以下是使用 curl 调用 API 的示例：

1. 提问查询：
   curl -X POST "http://localhost:8000/ask" \\
        -H "Content-Type: application/json" \\
        -d '{
          "question": "血糖低了怎么办？",
          "k": 3
        }'

2. 获取统计信息：
   curl "http://localhost:8000/stats"

3. 查看 FAQ 列表：
   curl "http://localhost:8000/faqs?skip=0&limit=5"

4. 访问 API 文档：
   浏览器打开: http://localhost:8000/docs

Python 代码示例：
""")

    print("""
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
    print(f"找到 {len(result['data'])} 个相关 FAQ")
    for faq in result["data"]:
        print(f"\\nQ: {faq['question']}")
        print(f"A: {faq['simple_answer']}")
        print(f"相似度: {faq['similarity']:.2%}")
""")


def main():
    """运行所有示例"""
    print("\n╔" + "=" * 58 + "╗")
    print("║" + " " * 12 + "医学 FAQ 知识库系统 - 使用示例" + " " * 14 + "║")
    print("╚" + "=" * 58 + "╝")

    examples = [
        ("解析 DOCX 文件", example_1_parse_docx),
        ("导出为 JSON", example_2_export_json),
        ("生成 Embedding 向量", example_3_embedding),
        ("向量搜索", example_4_vector_search),
        ("API 调用演示", example_5_api_usage),
    ]

    print("\n可用示例:")
    for i, (name, _) in enumerate(examples, 1):
        print(f"  {i}. {name}")

    print("\n使用方法:")
    print("  python examples.py           # 运行所有示例")
    print("  python examples.py 1-2       # 运行第 1-2 个示例")
    print("  python examples.py 3         # 运行第 3 个示例")

    # 解析命令行参数
    if len(sys.argv) > 1:
        # 运行指定的示例
        arg = sys.argv[1]

        if "-" in arg:
            # 范围指定: 1-3
            start, end = map(int, arg.split("-"))
            indices = range(start - 1, min(end, len(examples)))
        else:
            # 单个指定: 1
            try:
                idx = int(arg) - 1
                indices = [idx]
            except ValueError:
                indices = range(len(examples))

        for idx in indices:
            if 0 <= idx < len(examples):
                try:
                    examples[idx][1]()
                except Exception as e:
                    print(f"\n✗ 错误: {e}")
    else:
        # 默认运行所有（除了需要服务器的）
        for i in range(4):  # 示例 1-4
            try:
                examples[i][1]()
            except Exception as e:
                print(f"\n✗ 错误: {e}")

        # 显示 API 示例
        examples[4][1]()

    print("\n" + "=" * 60)
    print("✓ 示例运行完成")
    print("=" * 60)


if __name__ == "__main__":
    main()
