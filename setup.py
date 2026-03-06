"""
Setup 配置文件
用于安装医学 FAQ 知识库系统
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="medical-faq-rag",
    version="1.0.0",
    author="Your Name",
    description="医学问答知识库系统 - 基于语义搜索的 FAQ 检索",
    long_description=long_description,
    long_description_content_type="text/markdown",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.10",
    install_requires=[
        "python-docx>=0.8.11",
        "sentence-transformers>=2.2.0",
        "faiss-cpu>=1.7.4",
        "fastapi>=0.104.0",
        "uvicorn>=0.24.0",
        "pydantic>=2.0.0",
        "numpy>=1.24.0",
        "scikit-learn>=1.3.0",
    ],
)
