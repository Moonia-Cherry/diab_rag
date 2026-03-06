"""
DOCX 文档解析模块
用于解析 Word 文档并提取 FAQ 数据
"""

import re
from typing import List, Dict, Any, Optional
from pathlib import Path
from docx import Document
from docx.table import Table
from docx.text.paragraph import Paragraph
from docx.oxml.ns import qn
from docx.oxml.text.paragraph import CT_P


class DocxParser:
    """DOCX 文档解析器"""

    def __init__(self, docx_path: str):
        """
        初始化 DOCX 解析器

        Args:
            docx_path: DOCX 文件路径
        """
        self.docx_path = Path(docx_path)
        if not self.docx_path.exists():
            raise FileNotFoundError(f"文件不存在: {docx_path}")

        self.doc = Document(docx_path)
        self.faqs: List[Dict[str, Any]] = []

    def _get_paragraph_color(self, paragraph: Paragraph) -> Optional[str]:
        """
        获取段落的字体颜色 (RGB 颜色值)

        Args:
            paragraph: 段落对象

        Returns:
            RGB 颜色值字符串 (如 "FF0000") 或 None
        """
        try:
            for run in paragraph.runs:
                rPr = run._element.get_or_add_rPr()
                color = rPr.find(qn("w:color"))
                if color is not None:
                    return color.get(qn("w:val"))
        except Exception:
            pass
        return None

    def _is_paragraph_bold(self, paragraph: Paragraph) -> bool:
        """
        检查段落是否加粗

        Args:
            paragraph: 段落对象

        Returns:
            是否加粗
        """
        if not paragraph.runs:
            return False
        
        # 检查第一个 run（通常问题标题只有一个 run）
        for run in paragraph.runs:
            if run.text.strip():  # 只检查非空的 run
                return bool(run.bold)
        
        return False

    def _table_to_markdown(self, table: Table) -> str:
        """
        将 Word 表格转换为 Markdown 表格

        Args:
            table: Word 表格对象

        Returns:
            Markdown 格式的表格字符串
        """
        markdown_lines = []
        rows = table.rows

        if len(rows) == 0:
            return ""

        # 提取表头
        header_cells = [cell.text.strip() for cell in rows[0].cells]
        markdown_lines.append("| " + " | ".join(header_cells) + " |")

        # 分隔线
        markdown_lines.append("|" + "|".join(["---"] * len(header_cells)) + "|")

        # 提取数据行
        for row in rows[1:]:
            cells = [cell.text.strip() for cell in row.cells]
            markdown_lines.append("| " + " | ".join(cells) + " |")

        return "\n".join(markdown_lines)

    def _extract_question_id(self, text: str) -> Optional[int]:
        """
        从文本中提取问題编号

        规则: "数字." 开头，例如: "29. 糖尿病..."

        Args:
            text: 文本内容

        Returns:
            编号 (int) 或 None
        """
        match = re.match(r"^(\d+)\.", text.strip())
        if match:
            return int(match.group(1))
        return None

    def _is_question(self, text: str, is_bold: bool) -> bool:
        """
        判断是否为问题行

        条件：
        1. 以数字+点开头
        2. 段落为加粗

        Args:
            text: 文本
            is_bold: 是否加粗

        Returns:
            bool
        """
        return is_bold and bool(re.match(r"^\d+\.", text.strip()))

    def parse(self) -> List[Dict[str, Any]]:
        """
        解析 DOCX 文档，提取所有 FAQ

        Returns:
            FAQ 列表，每个元素包含: id, question, answer, simple_answer
        """
        self.faqs = []
        content_lines = []

        # 遍历文档中的所有块 (段落和表格)
        for element in self.doc.element.body:
            if isinstance(element, CT_P):
                # 段落
                para = element
                paragraph = None
                for p in self.doc.paragraphs:
                    if p._element == para:
                        paragraph = p
                        break

                if paragraph:
                    text = paragraph.text.strip()
                    if text:
                        color = self._get_paragraph_color(paragraph)
                        is_bold = self._is_paragraph_bold(paragraph)
                        # 标记：如果字体是红色（FF0000）则为通俗解答
                        content_lines.append({
                            "type": "paragraph",
                            "text": text,
                            "color": color,
                            "bold": is_bold
                        })

            elif isinstance(element, Table):
                # 表格
                table = element
                markdown_table = self._table_to_markdown(table)
                if markdown_table:
                    content_lines.append({
                        "type": "table",
                        "text": markdown_table,
                        "color": None,
                        "bold": False
                    })

        # 生成 FAQ 数据
        current_id = None
        current_question = None
        current_answer = []
        current_simple_answer = []

        for i, line in enumerate(content_lines):
            text = line["text"]
            color = line["color"]
            is_bold = line.get("bold", False)
            # 问题必须同时满足：1) 以数字+.开头  2) 文本加粗
            is_question = self._is_question(text, is_bold)

            if is_question:
                # 保存前一个 FAQ
                if current_id is not None:
                    self.faqs.append({
                        "id": current_id,
                        "question": current_question,
                        "answer": "\n".join(current_answer).strip(),
                        "simple_answer": "\n".join(current_simple_answer).strip()
                    })

                # 开始新的 FAQ
                current_id = self._extract_question_id(text)
                # 移除问题号，例如 "29. 糖尿病低血糖如何急救？" -> "糖尿病低血糖如何急救？"
                current_question = re.sub(r"^\d+\.\s*", "", text)
                current_answer = []
                current_simple_answer = []

            else:
                # 处理答案
                if text.startswith("答："):
                    # 标准答案
                    answer_text = text[2:].strip()
                    current_answer.append(answer_text)

                elif text.startswith("【通俗解答】"):
                    # 通俗解答标记
                    simple_text = text.replace("【通俗解答】", "").replace("：", "", 1).strip()
                    if simple_text:
                        current_simple_answer.append(simple_text)

                elif "通俗解答" in text or (color and color.upper() == "FF0000"):
                    # 红色字体或包含通俗解答的内容
                    current_simple_answer.append(text)

                else:
                    # 默认添加到标准答案
                    if current_question is not None:
                        if current_answer or not current_simple_answer:
                            current_answer.append(text)
                        else:
                            current_simple_answer.append(text)

        # 保存最后一个 FAQ
        if current_id is not None:
            self.faqs.append({
                "id": current_id,
                "question": current_question,
                "answer": "\n".join(current_answer).strip(),
                "simple_answer": "\n".join(current_simple_answer).strip()
            })

        return self.faqs

    def get_faqs(self) -> List[Dict[str, Any]]:
        """
        获取解析结果

        Returns:
            FAQ 列表
        """
        return self.faqs


# 示例用法
if __name__ == "__main__":
    # 示例：解析 DOCX 文件
    try:
        parser = DocxParser("data/faq.docx")
        faqs = parser.parse()

        print(f"总共解析出 {len(faqs)} 个 FAQ\n")

        for i, faq in enumerate(faqs[:3]):  # 显示前 3 个
            print(f"=== FAQ {i+1} ===")
            print(f"ID: {faq['id']}")
            print(f"问题: {faq['question']}")
            print(f"答案: {faq['answer'][:100]}...")
            print(f"通俗解答: {faq['simple_answer'][:100]}...")
            print()

    except FileNotFoundError as e:
        print(f"错误: {e}")
