"""
构建向量索引脚本
将 DOCX → JSON → Embedding → FAISS 索引
"""

import sys
from pathlib import Path
import json

# 添加项目路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from parser.docx_parser import DocxParser
from parser.export_json import JsonExporter
from vector.embedding import EmbeddingModel
from vector.vector_store import VectorStore
from config_manager import ConfigManager


def build_index(
    docx_path: str = "data/faq.docx",
    json_output: str = "data/faq.json",
    index_output: str = "data/vector_index",
    use_bge_prefix: bool = True,
    force_rebuild: bool = False
) -> None:
    """
    构建完整的向量索引

    流程:
    1. 解析 DOCX 文件
    2. 导出为 JSON
    3. 生成 Embedding
    4. 构建 FAISS 索引

    Args:
        docx_path: DOCX 文件路径
        json_output: JSON 输出路径
        index_output: 向量索引输出路径
        use_bge_prefix: 是否使用 BGE query:/passage: 前缀
        force_rebuild: 是否强制重建（跳过 JSON 检查）

    Returns:
        None
    """
    print("=" * 60)
    print("医学 FAQ 知识库 - 向量索引构建")
    print("=" * 60)

    # 初始化配置管理器
    config = ConfigManager()

    # 步骤 1: 解析 DOCX
    print("\n[1/5] 正在解析 DOCX 文件...")
    print(f"      输入文件: {docx_path}")

    try:
        parser = DocxParser(docx_path)
        faqs = parser.parse()
        print(f"      ✓ 成功解析 {len(faqs)} 个 FAQ")

    except FileNotFoundError:
        print(f"      ✗ 错误: 文件不存在 - {docx_path}")
        print("\n提示:")
        print(f"      1. 请确保 DOCX 文件存在: {Path(docx_path).absolute()}")
        print("      2. 你可以使用一个示例 DOCX 文件来测试此脚本")
        return

    except Exception as e:
        print(f"      ✗ 错误: {e}")
        return

    if not faqs:
        print("      ✗ 错误: 未能解析任何 FAQ")
        return

    # 步骤 2: 导出为 JSON
    print("\n[2/5] 正在导出为 JSON...")
    print(f"      输出文件: {json_output}")

    try:
        exporter = JsonExporter(json_output)
        exporter.export(faqs)

    except Exception as e:
        print(f"      ✗ 错误: {e}")
        return

    # 步骤 3: 生成 Embedding
    print("\n[3/5] 正在生成向量嵌入...")
    print(f"      模型: BAAI/bge-base-zh")
    print("      (首次运行会自动下载模型，约 400MB)")

    try:
        embedding_model = EmbeddingModel(model_name="BAAI/bge-base-zh")
        print(f"      ✓ 向量维度: {embedding_model.get_embedding_dim()}")

    except Exception as e:
        print(f"      ✗ 错误: {e}")
        return

    # 步骤 4: 配置前缀设置
    print("\n[4/5] 配置 BGE 前缀模式...")
    print(f"      使用 BGE 前缀: {'是' if use_bge_prefix else '否'}")
    if use_bge_prefix:
        print("      • 查询文本将前缀: 'query: '")
        print("      • FAQ文本将前缀: 'passage: '")
        print("      • 这能提高 2-3 倍的召回质量")
    else:
        print("      • 不使用任何前缀")
        print("      ⚠ 注意：BGE 模型需要前缀以获得最佳性能")

    # 步骤 5: 构建 FAISS 索引
    print("\n[5/5] 正在构建 FAISS 索引...")
    print(f"      索引类型: FlatL2")

    try:
        vector_store = VectorStore(
            embedding_model=embedding_model,
            index_type="flat",
            use_bge_prefix=use_bge_prefix
        )
        vector_store.add_faqs(faqs)
        vector_store.save(index_output)

        print(f"      ✓ 索引已保存")
        print(f"      ✓ 索引文件: {index_output}.index")
        print(f"      ✓ 数据文件: {index_output}.pkl")

    except Exception as e:
        print(f"      ✗ 错误: {e}")
        return

    # 保存配置
    print("\n[CONFIG] 正在保存配置文件...")
    config.update({
        "model_name": "BAAI/bge-base-zh",
        "use_bge_prefix": use_bge_prefix,
        "index_type": "flat",
        "embedding_dim": embedding_model.get_embedding_dim()
    })
    config.save()

    # 完成
    print("\n" + "=" * 60)
    print("✓ 索引构建完成！")
    print("=" * 60)

    print("\n接下来的步骤:")
    print("  1. 启动 API 服务: python api/main.py")
    print("  2. 访问 API 文档: http://localhost:8000/docs")
    print("  3. 提问示例:")
    print("     curl -X POST 'http://localhost:8000/ask' \\")
    print("          -H 'Content-Type: application/json' \\")
    print("          -d '{\"question\": \"血糖低了怎么办？\", \"k\": 3}'")
    print("\n配置信息:")
    config.print_config()


def print_faq_preview(json_path: str, num_preview: int = 3) -> None:
    """
    打印 FAQ 预览

    Args:
        json_path: JSON 文件路径
        num_preview: 预览数量

    Returns:
        None
    """
    try:
        faqs = JsonExporter.load(json_path)
        print(f"\n[FAQ 预览] 显示前 {num_preview} 个 FAQ:\n")

        for i, faq in enumerate(faqs[:num_preview], 1):
            print(f"--- FAQ {i} (ID: {faq['id']}) ---")
            print(f"问题: {faq['question']}")
            print(f"答案: {faq['answer'][:100]}...")
            print(f"通俗解答: {faq['simple_answer'][:100]}...")
            print()

    except Exception as e:
        print(f"无法加载预览: {e}")


def create_sample_docx() -> None:
    """
    创建示例 DOCX 文件供测试

    需要安装 python-docx

    Returns:
        None
    """
    try:
        from docx import Document
        from docx.shared import Pt, RGBColor

        doc = Document()

        # 添加标题
        title = doc.add_paragraph("医学 FAQ 知识库")
        title_format = title.runs[0]
        title_format.font.size = Pt(16)
        title_format.font.bold = True

        # 添加示例 FAQ
        faqs_data = [
            {
                "question": "29. 糖尿病低血糖如何急救？",
                "answer": "答：遵循\"151515\"原则：\n1. 迫使患者进食15g含糖食物（如1块饼干）。\n2. 15分钟后复测血糖。\n3. 若未恢复，重复直至血糖＞3.9 mmol/L。",
                "simple": "【通俗解答】：记住\"151515\"：\n1. 吃15颗葡萄干（或喝半杯果汁）。\n2. 等15分钟再测血糖。\n3. 还没好就再吃一次。"
            },
            {
                "question": "30. 血糖监测的频率是多少？",
                "answer": "答：血糖监测频率取决于患者类型：\n1. 使用胰岛素的患者：每天 4-7 次\n2. 使用口服药物的患者：每天 2-3 次\n3. 生活方式管理的患者：每周至少 2 次",
                "simple": "【通俗解答】：\n一般来说，每天至少检查一次血糖。如果使用胰岛素，需要更频繁地检查。"
            }
        ]

        for faq in faqs_data:
            doc.add_paragraph(faq["question"])
            doc.add_paragraph(faq["answer"])
            
            # 添加红色文本的通俗解答
            simple_para = doc.add_paragraph(faq["simple"])
            for run in simple_para.runs:
                run.font.color.rgb = RGBColor(255, 0, 0)

        output_path = "data/faq.docx"
        doc.save(output_path)
        print(f"✓ 示例 DOCX 文件已创建: {output_path}")

    except ImportError:
        print("✗ 未安装 python-docx，无法创建示例文件")


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="构建医学 FAQ 知识库索引")
    parser.add_argument(
        "--docx",
        default="data/faq.docx",
        help="DOCX 文件路径 (默认: data/faq.docx)"
    )
    parser.add_argument(
        "--json",
        default="data/faq.json",
        help="JSON 输出路径 (默认: data/faq.json)"
    )
    parser.add_argument(
        "--index",
        default="data/vector_index",
        help="向量索引输出路径 (默认: data/vector_index)"
    )
    parser.add_argument(
        "--use-bge-prefix",
        action="store_true",
        default=True,
        help="使用 BGE query:/passage: 前缀以提高召回质量 (默认: 启用)"
    )
    parser.add_argument(
        "--no-bge-prefix",
        action="store_false",
        dest="use_bge_prefix",
        help="禁用 BGE 前缀"
    )
    parser.add_argument(
        "--create-sample",
        action="store_true",
        help="创建示例 DOCX 文件"
    )
    parser.add_argument(
        "--preview",
        action="store_true",
        help="构建后显示 FAQ 预览"
    )

    args = parser.parse_args()

    # 创建示例文件
    if args.create_sample:
        create_sample_docx()
        args.docx = "data/faq.docx"

    # 构建索引
    build_index(
        docx_path=args.docx,
        json_output=args.json,
        index_output=args.index,
        use_bge_prefix=args.use_bge_prefix
    )

    # 显示预览
    if args.preview:
        print_faq_preview(args.json)
