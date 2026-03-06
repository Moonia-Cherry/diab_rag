#!/usr/bin/env python3
"""
项目验证脚本
验证所有核心功能是否正常工作
"""

import sys
import subprocess
from pathlib import Path


def check_python_version():
    """检查 Python 版本"""
    print("[1/6] 检查 Python 版本...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 10:
        print(f"  ✓ Python {version.major}.{version.minor}.{version.micro}")
        return True
    else:
        print(f"  ✗ Python 版本过低 ({version.major}.{version.minor}), 需要 3.10+")
        return False


def check_dependencies():
    """检查依赖包"""
    print("\n[2/6] 检查依赖包...")
    dependencies = [
        ("docx", "python-docx"),
        ("sentence_transformers", "sentence-transformers"),
        ("faiss", "faiss-cpu"),
        ("fastapi", "fastapi"),
        ("uvicorn", "uvicorn"),
        ("pydantic", "pydantic"),
        ("numpy", "numpy"),
    ]

    all_ok = True
    for module_name, package_name in dependencies:
        try:
            __import__(module_name)
            print(f"  ✓ {package_name}")
        except ImportError:
            print(f"  ✗ {package_name} (未安装)")
            all_ok = False

    if not all_ok:
        print("\n  解决方案: pip install -r requirements.txt")

    return all_ok


def check_project_structure():
    """检查项目结构"""
    print("\n[3/6] 检查项目结构...")
    required_files = [
        "parser/__init__.py",
        "parser/docx_parser.py",
        "parser/export_json.py",
        "vector/__init__.py",
        "vector/embedding.py",
        "vector/vector_store.py",
        "api/__init__.py",
        "api/main.py",
        "build_index.py",
        "examples.py",
        "test_api.py",
        "test_system.py",
        "requirements.txt",
        "README.md",
    ]

    all_ok = True
    for file_path in required_files:
        if Path(file_path).exists():
            print(f"  ✓ {file_path}")
        else:
            print(f"  ✗ {file_path} (缺失)")
            all_ok = False

    return all_ok


def test_imports():
    """测试模块导入"""
    print("\n[4/6] 测试模块导入...")
    try:
        print("  导入 parser 模块...", end="")
        sys.path.insert(0, ".")
        from parser import DocxParser, JsonExporter
        print(" ✓")

        print("  导入 vector 模块...", end="")
        from vector import EmbeddingModel, VectorStore
        print(" ✓")

        print("  导入 api 模块...", end="")
        from api import app
        print(" ✓")

        return True
    except Exception as e:
        print(f" ✗\n  错误: {e}")
        return False


def test_basic_functionality():
    """测试基本功能"""
    print("\n[5/6] 测试基本功能...")
    try:
        from vector.embedding import EmbeddingModel
        import numpy as np

        print("  初始化 Embedding 模型...", end="")
        model = EmbeddingModel()
        print(" ✓")

        print("  测试文本编码...", end="")
        text = "这是一个测试文本"
        embedding = model.encode(text)
        assert isinstance(embedding, np.ndarray), "返回值类型错误"
        assert embedding.shape[0] == 384, f"向量维度错误 (期望 384, 得到 {embedding.shape[0]})"
        print(" ✓")

        print("  测试批量编码...", end="")
        texts = ["文本1", "文本2", "文本3"]
        embeddings = model.encode(texts)
        assert embeddings.shape == (3, 384), f"矩阵维度错误"
        print(" ✓")

        return True
    except Exception as e:
        print(f" ✗\n  错误: {e}")
        return False


def check_data_files():
    """检查数据文件"""
    print("\n[6/6] 检查数据文件...")

    data_dir = Path("data")
    if not data_dir.exists():
        print(f"  ⚠ data/ 目录不存在 (首次运行需要创建)")
        return True

    print(f"  ✓ data/ 目录存在")

    json_file = data_dir / "faq.json"
    if json_file.exists():
        with open(json_file) as f:
            import json
            data = json.load(f)
            print(f"  ✓ faq.json 存在 ({len(data)} 个 FAQ)")
    else:
        print(f"  ⚠ faq.json 不存在 (运行 build_index.py 创建)")

    index_file = data_dir / "vector_index.index"
    if index_file.exists():
        size_mb = index_file.stat().st_size / 1024 / 1024
        print(f"  ✓ vector_index.index 存在 ({size_mb:.1f} MB)")
    else:
        print(f"  ⚠ vector_index.index 不存在 (运行 build_index.py 创建)")

    return True


def main():
    """运行所有检查"""
    print("\n" + "=" * 60)
    print("医学 FAQ 知识库系统 - 项目验证")
    print("=" * 60)

    results = []

    # 运行所有检查
    results.append(("Python 版本", check_python_version()))
    results.append(("依赖包", check_dependencies()))
    results.append(("项目结构", check_project_structure()))
    results.append(("模块导入", test_imports()))
    results.append(("基本功能", test_basic_functionality()))
    results.append(("数据文件", check_data_files()))

    # 总结
    print("\n" + "=" * 60)
    print("验证总结")
    print("=" * 60)

    passed = sum(1 for _, result in results if result)
    total = len(results)

    for name, result in results:
        status = "✓ 通过" if result else "✗ 失败"
        print(f"  {status}: {name}")

    print(f"\n总体: {passed}/{total} 个检查通过")

    if passed == total:
        print("\n✓ 系统环境配置完毕！")
        print("\n后续步骤:")
        print("  1. python build_index.py --create-sample  (创建示例)")
        print("  2. python build_index.py                  (构建索引)")
        print("  3. python api/main.py                     (启动 API)")
        print("  4. python test_api.py test               (测试 API)")
        return 0
    else:
        print("\n✗ 存在问题，请解决后重试")
        return 1


if __name__ == "__main__":
    sys.exit(main())
