"""
JSON 导出模块
将解析结果保存为 JSON 文件
"""

import json
from typing import List, Dict, Any
from pathlib import Path


class JsonExporter:
    """JSON 导出器"""

    def __init__(self, output_path: str = "data/faq.json"):
        """
        初始化 JSON 导出器

        Args:
            output_path: 输出文件路径
        """
        self.output_path = Path(output_path)

    def export(self, faqs: List[Dict[str, Any]]) -> None:
        """
        将 FAQ 列表导出为 JSON 文件

        Args:
            faqs: FAQ 列表

        Returns:
            None
        """
        # 确保输出目录存在
        self.output_path.parent.mkdir(parents=True, exist_ok=True)

        # 写入 JSON 文件
        with open(self.output_path, "w", encoding="utf-8") as f:
            json.dump(faqs, f, ensure_ascii=False, indent=2)

        print(f"✓ 已导出 {len(faqs)} 个 FAQ 到 {self.output_path}")

    @staticmethod
    def load(file_path: str) -> List[Dict[str, Any]]:
        """
        从 JSON 文件加载 FAQ 数据

        Args:
            file_path: JSON 文件路径

        Returns:
            FAQ 列表
        """
        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data


# 示例用法
if __name__ == "__main__":
    # 示例：导出 FAQ 到 JSON
    sample_faqs = [
        {
            "id": 29,
            "question": "糖尿病低血糖如何急救？",
            "answer": "遵循\"151515\"原则：\n1. 迫使患者进食15g含糖食物（如1块饼干）。\n2. 15分钟后复测血糖。\n3. 若未恢复，重复直至血糖＞3.9 mmol/L。",
            "simple_answer": "记住\"151515\"：\n1. 吃15颗葡萄干（或喝半杯果汁）。\n2. 等15分钟再测血糖。\n3. 还没好就再吃一次。"
        }
    ]

    exporter = JsonExporter("data/faq.json")
    exporter.export(sample_faqs)

    # 验证加载
    loaded = JsonExporter.load("data/faq.json")
    print(f"\n✓ 已加载 {len(loaded)} 个 FAQ")
    print(f"第一个 FAQ: {loaded[0]['question']}")
