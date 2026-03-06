#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
BGE 前缀模式演示脚本
展示如何检查和测试 BGE 前缀功能
"""

import sys
from pathlib import Path
import json

# 添加项目路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from config_manager import ConfigManager
from vector.vector_store import VectorStore


def print_header(title):
    """打印标题"""
    print("\n" + "=" * 60)
    print(f"  {title}")
    print("=" * 60)


def print_section(title):
    """打印章节"""
    print(f"\n【{title}】")
    print("-" * 60)


def check_config():
    """检查配置"""
    print_section("1. 检查配置文件")
    
    config = ConfigManager()
    
    if not Path("config.json").exists():
        print("⚠ 配置文件不存在")
        print("  提示: 请先运行 python build_index.py --create-sample")
        return False
    
    print(f"✓ 配置文件已找到: config.json")
    print(f"\n配置内容:")
    config.print_config()
    
    return True


def check_vector_store():
    """检查向量存储"""
    print_section("2. 检查向量存储")
    
    index_path = "data/vector_index"
    
    if not Path(f"{index_path}.pkl").exists():
        print(f"⚠ 向量索引不存在: {index_path}")
        print("  提示: 请先运行 python build_index.py")
        return None
    
    try:
        vector_store = VectorStore.load(index_path)
        print(f"✓ 向量存储已加载")
        print(f"\n向量存储信息:")
        print(f"  • FAQ 数量: {len(vector_store.faqs)}")
        print(f"  • 向量维度: {vector_store.embedding_dim}")
        print(f"  • 索引类型: {vector_store.index_type}")
        print(f"  • BGE前缀: {'启用' if vector_store.use_bge_prefix else '禁用'}")
        return vector_store
    except Exception as e:
        print(f"✗ 加载向量存储失败: {e}")
        return None


def test_search(vector_store):
    """测试搜索功能"""
    print_section("3. 测试搜索功能")
    
    if vector_store is None:
        print("⚠ 向量存储不可用，跳过")
        return
    
    test_queries = [
        "血糖低了怎么办？",
        "糖尿病能吃水果吗？",
        "如何监测血糖？"
    ]
    
    print(f"BGE前缀模式: {'启用' if vector_store.use_bge_prefix else '禁用'}")
    print(f"\n测试查询:")
    
    for i, query in enumerate(test_queries, 1):
        print(f"\n{i}. 查询: \"{query}\"")
        print(f"   前缀处理: {'query: ' + query if vector_store.use_bge_prefix else '(无前缀)'}")
        
        try:
            results = vector_store.search(query, k=2)
            
            for j, result in enumerate(results, 1):
                similarity = result.get('similarity', 0)
                print(f"   结果 {j}: {result['question'][:50]}")
                print(f"           相似度: {similarity:.4f}")
        except Exception as e:
            print(f"   ✗ 搜索失败: {e}")


def compare_modes():
    """对比前缀和非前缀模式"""
    print_section("4. 前缀模式对比")
    
    config = ConfigManager()
    current_prefix = config.get("use_bge_prefix", True)
    
    print(f"当前模式: {'启用前缀' if current_prefix else '禁用前缀'}")
    print("\n切换方式:")
    print(f"  • 启用前缀: python build_index.py")
    print(f"  • 禁用前缀: python build_index.py --no-bge-prefix")
    
    print("\n性能要求:")
    print("┌─────────────┬──────────┬──────────┐")
    print("│   模式      │ 质量    │ 速度     │")
    print("├─────────────┼──────────┼──────────┤")
    print("│ 启用前缀    │ ⭐⭐⭐⭐⭐ │ 相同     │")
    print("│ 禁用前缀    │ ⭐⭐    │ 相同     │")
    print("└─────────────┴──────────┴──────────┘")
    print("\n推荐: 始终使用启用前缀的模式获得最佳效果")


def print_usage_examples():
    """打印使用示例"""
    print_section("5. 使用示例")
    
    print("构建索引:")
    print("  # 启用前缀（推荐）")
    print("  python build_index.py --create-sample")
    print("  python build_index.py")
    print("")
    print("  # 禁用前缀")
    print("  python build_index.py --no-bge-prefix")
    
    print("\n\n启动 API 服务:")
    print("  python api/main.py")
    
    print("\n\n测试 API:")
    print('  curl -X POST "http://localhost:8000/ask" \\')
    print('    -H "Content-Type: application/json" \\')
    print('    -d \'{"question": "血糖低了怎么办？", "k": 3}\'')
    
    print("\n\n查看统计信息:")
    print('  curl http://localhost:8000/stats')


def main():
    """主函数"""
    print_header("BGE 前缀模式检查工具")
    
    # 检查配置
    if not check_config():
        print("\n✗ 配置检查失败")
        return
    
    # 检查向量存储
    vector_store = check_vector_store()
    
    # 测试搜索
    if vector_store:
        test_search(vector_store)
    
    # 对比模式
    compare_modes()
    
    # 打印使用示例
    print_usage_examples()
    
    # 总结
    print_header("检查完成")
    print("\n✓ 所有检查已完成")
    print("\n下一步:")
    print("  1. 确认 BGE 前缀设置")
    print("  2. 运行 python api/main.py 启动服务")
    print("  3. 访问 http://localhost:8000/docs 查看 API 文档")


if __name__ == "__main__":
    main()
