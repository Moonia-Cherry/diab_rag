"""
单元测试
"""

import unittest
import json
import tempfile
from pathlib import Path
import sys

project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from parser.export_json import JsonExporter
from vector.embedding import EmbeddingModel
from vector.vector_store import VectorStore


class TestJsonExporter(unittest.TestCase):
    """JSON 导出器测试"""

    def setUp(self):
        """测试前准备"""
        self.temp_dir = tempfile.TemporaryDirectory()
        self.temp_path = Path(self.temp_dir.name)

    def tearDown(self):
        """测试后清理"""
        self.temp_dir.cleanup()

    def test_export_and_load(self):
        """测试导出和加载"""
        # 准备测试数据
        faqs = [
            {"id": 1, "question": "Q1", "answer": "A1", "simple_answer": "SA1"},
            {"id": 2, "question": "Q2", "answer": "A2", "simple_answer": "SA2"},
        ]

        # 导出
        output_path = self.temp_path / "test_faq.json"
        exporter = JsonExporter(str(output_path))
        exporter.export(faqs)

        # 验证文件存在
        self.assertTrue(output_path.exists())

        # 加载
        loaded = JsonExporter.load(str(output_path))

        # 验证数据
        self.assertEqual(len(loaded), 2)
        self.assertEqual(loaded[0]["id"], 1)
        self.assertEqual(loaded[0]["question"], "Q1")


class TestEmbeddingModel(unittest.TestCase):
    """Embedding 模型测试"""

    @classmethod
    def setUpClass(cls):
        """一次性准备"""
        cls.embedding_model = EmbeddingModel()

    def test_single_encode(self):
        """测试单个文本编码"""
        text = "这是一个测试文本"
        embedding = self.embedding_model.encode(text)

        self.assertEqual(len(embedding.shape), 1)
        self.assertEqual(embedding.shape[0], 384)

    def test_batch_encode(self):
        """测试批量编码"""
        texts = ["文本1", "文本2", "文本3"]
        embeddings = self.embedding_model.encode(texts)

        self.assertEqual(len(embeddings.shape), 2)
        self.assertEqual(embeddings.shape[0], 3)
        self.assertEqual(embeddings.shape[1], 384)

    def test_embedding_dimension(self):
        """测试向量维度"""
        dim = self.embedding_model.get_embedding_dim()
        self.assertEqual(dim, 384)


class TestVectorStore(unittest.TestCase):
    """向量存储测试"""

    def setUp(self):
        """测试前准备"""
        self.embedding_model = EmbeddingModel()
        self.vector_store = VectorStore(
            embedding_model=self.embedding_model,
            index_type="flat"
        )

        # 准备测试数据
        self.test_faqs = [
            {
                "id": 1,
                "question": "糖尿病是什么？",
                "answer": "糖尿病是...",
                "simple_answer": "血糖高的病..."
            },
            {
                "id": 2,
                "question": "如何检测血糖？",
                "answer": "使用血糖仪...",
                "simple_answer": "扎手指测血糖..."
            },
            {
                "id": 3,
                "question": "血糖低了怎么办？",
                "answer": "立即进食含糖食物...",
                "simple_answer": "快点吃糖..."
            }
        ]

    def test_add_faqs(self):
        """测试添加 FAQ"""
        self.vector_store.add_faqs(self.test_faqs)
        self.assertEqual(len(self.vector_store.faqs), 3)
        self.assertIsNotNone(self.vector_store.embeddings)

    def test_search(self):
        """测试搜索"""
        self.vector_store.add_faqs(self.test_faqs)

        results = self.vector_store.search("血糖低怎么办", k=2)

        self.assertEqual(len(results), 2)
        self.assertIn("similarity", results[0])
        self.assertIn("distance", results[0])

        # 第一个结果应该是最相关的
        self.assertEqual(results[0]["id"], 3)

    def test_save_and_load(self):
        """测试保存和加载"""
        temp_dir = tempfile.TemporaryDirectory()
        save_path = Path(temp_dir.name) / "test_index"

        # 添加数据并保存
        self.vector_store.add_faqs(self.test_faqs)
        self.vector_store.save(str(save_path))

        # 验证文件存在
        self.assertTrue(Path(str(save_path) + ".index").exists())
        self.assertTrue(Path(str(save_path) + ".pkl").exists())

        # 加载
        loaded_store = VectorStore.load(str(save_path))

        # 验证数据
        self.assertEqual(len(loaded_store.faqs), 3)
        self.assertEqual(loaded_store.embedding_dim, 384)

        # 验证搜索功能
        results = loaded_store.search("血糖低怎么办", k=1)
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["id"], 3)

        temp_dir.cleanup()


class TestIntegration(unittest.TestCase):
    """集成测试"""

    def test_complete_workflow(self):
        """测试完整工作流"""
        temp_dir = tempfile.TemporaryDirectory()
        temp_path = Path(temp_dir.name)

        # 1. 准备测试数据
        faqs = [
            {"id": 1, "question": "Q1", "answer": "Answer 1", "simple_answer": "Simple 1"},
            {"id": 2, "question": "Q2", "answer": "Answer 2", "simple_answer": "Simple 2"},
        ]

        # 2. 导出 JSON
        json_path = temp_path / "test_faq.json"
        exporter = JsonExporter(str(json_path))
        exporter.export(faqs)

        # 3. 加载和建立向量库
        loaded_faqs = JsonExporter.load(str(json_path))
        embedding_model = EmbeddingModel()
        vector_store = VectorStore(embedding_model=embedding_model)
        vector_store.add_faqs(loaded_faqs)

        # 4. 保存向量库
        index_path = temp_path / "test_index"
        vector_store.save(str(index_path))

        # 5. 加载并搜索
        loaded_store = VectorStore.load(str(index_path))
        results = loaded_store.search("Q1", k=1)

        # 6. 验证
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["question"], "Q1")

        temp_dir.cleanup()


def run_tests():
    """运行测试"""
    # 创建测试套件
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()

    # 添加测试类
    suite.addTests(loader.loadTestsFromTestCase(TestJsonExporter))
    suite.addTests(loader.loadTestsFromTestCase(TestEmbeddingModel))
    suite.addTests(loader.loadTestsFromTestCase(TestVectorStore))
    suite.addTests(loader.loadTestsFromTestCase(TestIntegration))

    # 运行测试
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    return result.wasSuccessful()


if __name__ == "__main__":
    print("=" * 60)
    print("医学 FAQ 知识库系统 - 单元测试")
    print("=" * 60)
    print()

    success = run_tests()

    print()
    print("=" * 60)
    if success:
        print("✓ 所有测试通过！")
    else:
        print("✗ 有测试失败")
    print("=" * 60)

    sys.exit(0 if success else 1)
