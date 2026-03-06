"""
API 测试客户端
用于测试和演示 API 功能
"""

import requests
import json
from typing import List, Dict, Any, Optional
import time


class MedicalFAQClient:
    """医学 FAQ API 客户端"""

    def __init__(self, base_url: str = "http://localhost:8000"):
        """
        初始化客户端

        Args:
            base_url: API 基础 URL
        """
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()

    def ask(self, question: str, k: int = 3) -> Optional[Dict[str, Any]]:
        """
        提问查询

        Args:
            question: 问题文本
            k: 返回结果数量

        Returns:
            API 响应 JSON
        """
        try:
            response = self.session.post(
                f"{self.base_url}/ask",
                json={"question": question, "k": k}
            )
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            print(f"✗ 请求失败: {e}")
            return None

    def get_stats(self) -> Optional[Dict[str, Any]]:
        """
        获取知识库统计

        Returns:
            统计信息 JSON
        """
        try:
            response = self.session.get(f"{self.base_url}/stats")
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            print(f"✗ 请求失败: {e}")
            return None

    def list_faqs(self, skip: int = 0, limit: int = 10) -> Optional[Dict[str, Any]]:
        """
        获取 FAQ 列表

        Args:
            skip: 跳过的记录数
            limit: 返回的记录数

        Returns:
            FAQ 列表 JSON
        """
        try:
            response = self.session.get(
                f"{self.base_url}/faqs",
                params={"skip": skip, "limit": limit}
            )
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            print(f"✗ 请求失败: {e}")
            return None

    def health_check(self) -> bool:
        """
        健康检查

        Returns:
            服务是否在线
        """
        try:
            response = self.session.get(f"{self.base_url}/", timeout=2)
            return response.status_code == 200
        except requests.RequestException:
            return False


def print_faq_result(result: Dict[str, Any]) -> None:
    """打印 FAQ 搜索结果"""
    if not result.get("success"):
        print(f"✗ 错误: {result.get('message', '未知错误')}")
        return

    message = result.get("message", "")
    data = result.get("data", [])

    print(f"\n✓ {message}\n")

    for i, faq in enumerate(data, 1):
        print(f"[结果 {i}]")
        print(f"  ID: {faq['id']}")
        print(f"  问题: {faq['question']}")
        print(f"  相似度: {faq['similarity']:.2%}")
        print(f"  答案: {faq['simple_answer'][:100]}...")
        if i < len(data):
            print()


def run_tests():
    """运行测试集"""
    print("\n" + "=" * 60)
    print("医学 FAQ 知识库 - API 测试客户端")
    print("=" * 60)

    # 初始化客户端
    client = MedicalFAQClient()

    # 健康检查
    print("\n[1/4] 健康检查...")
    if not client.health_check():
        print("✗ API 服务未运行")
        print("  请运行: python api/main.py")
        return

    print("✓ API 服务在线")

    # 获取统计
    print("\n[2/4] 获取知识库统计...")
    stats = client.get_stats()
    if stats:
        print(f"✓ 知识库统计:")
        print(f"  总 FAQ 数: {stats['total_faqs']}")
        print(f"  向量维度: {stats['embedding_dim']}")
        print(f"  索引类型: {stats['index_type']}")
    else:
        print("✗ 获取统计失败")
        return

    # 测试搜索
    print("\n[3/4] 测试搜索功能...")

    test_queries = [
        "血糖低了怎么办？",
        "如何检测血糖？",
        "糖尿病饮食注意什么？",
    ]

    for query in test_queries:
        print(f"\n【查询】: {query}")
        result = client.ask(query, k=2)
        if result:
            print_faq_result(result)
        time.sleep(0.5)  # 避免请求过快

    # 获取 FAQ 列表
    print("\n[4/4] 获取 FAQ 列表...")
    faq_list = client.list_faqs(skip=0, limit=3)
    if faq_list:
        print(f"✓ 获取 {faq_list['total']} 个 FAQ 中的 {len(faq_list['faqs'])} 个:")
        for i, faq in enumerate(faq_list["faqs"], 1):
            print(f"  {i}. [{faq['id']}] {faq['question'][:40]}...")

    print("\n" + "=" * 60)
    print("✓ 测试完成")
    print("=" * 60)


def interactive_mode():
    """交互模式"""
    print("\n" + "=" * 60)
    print("医学 FAQ 知识库 - 交互模式")
    print("=" * 60)
    print("输入问题进行查询，输入 'quit' 退出\n")

    client = MedicalFAQClient()

    # 检查连接
    if not client.health_check():
        print("✗ 无法连接到 API 服务")
        print("  请运行: python api/main.py")
        return

    while True:
        try:
            question = input("\n您的问题: ").strip()

            if question.lower() in ["quit", "exit", "q"]:
                print("\n再见！")
                break

            if not question:
                print("请输入一个问题")
                continue

            print("\n搜索中...")
            start_time = time.time()

            result = client.ask(question, k=3)

            elapsed = time.time() - start_time
            print(f"（搜索耗时: {elapsed:.2f}s）")

            if result:
                print_faq_result(result)
            else:
                print("✗ 搜索失败，请重试")

        except KeyboardInterrupt:
            print("\n\n再见！")
            break
        except Exception as e:
            print(f"✗ 错误: {e}")


def benchmark():
    """性能测试"""
    print("\n" + "=" * 60)
    print("医学 FAQ 知识库 - 性能测试")
    print("=" * 60)

    client = MedicalFAQClient()

    if not client.health_check():
        print("✗ API 服务未运行")
        return

    # 测试查询集
    test_queries = [
        "血糖低了怎么办？",
        "如何检测血糖？",
        "糖尿病饮食注意什么？",
        "如何预防低血糖？",
    ]

    print(f"\n运行 {len(test_queries)} 次查询...")
    times = []

    for query in test_queries:
        start = time.time()
        result = client.ask(query, k=1)
        duration = time.time() - start
        times.append(duration)
        print(f"  {query[:20]}... : {duration*1000:.1f}ms")

    # 统计
    avg_time = sum(times) / len(times)
    min_time = min(times)
    max_time = max(times)

    print(f"\n性能统计:")
    print(f"  平均响应时间: {avg_time*1000:.1f}ms")
    print(f"  最小响应时间: {min_time*1000:.1f}ms")
    print(f"  最大响应时间: {max_time*1000:.1f}ms")
    print(f"  每秒查询数: {1/avg_time:.1f} QPS")


def main():
    """主函数"""
    import sys

    if len(sys.argv) > 1:
        command = sys.argv[1]

        if command == "test":
            run_tests()
        elif command == "interactive":
            interactive_mode()
        elif command == "benchmark":
            benchmark()
        else:
            print(f"未知命令: {command}")
            print("可用命令: test, interactive, benchmark")
    else:
        print("\n用法:")
        print("  python test_api.py test          - 运行测试")
        print("  python test_api.py interactive   - 交互模式")
        print("  python test_api.py benchmark     - 性能测试")
        print("\n快速开始:")
        print("  python test_api.py test")


if __name__ == "__main__":
    main()
