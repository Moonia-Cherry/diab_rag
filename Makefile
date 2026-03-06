.PHONY: help install install-dev test lint format clean run-api build-index quick-start docker-build docker-run

# 默认目标
help:
	@echo "医学 FAQ 知识库系统 - 可用命令"
	@echo "================================"
	@echo "安装与配置:"
	@echo "  make install         - 安装项目依赖"
	@echo "  make install-dev     - 安装开发依赖"
	@echo ""
	@echo "开发与测试:"
	@echo "  make test            - 运行单元测试"
	@echo "  make lint            - 代码检查"
	@echo "  make format          - 代码格式化"
	@echo ""
	@echo "运行:"
	@echo "  make build-index     - 构建向量索引"
	@echo "  make run-api         - 启动 API 服务"
	@echo "  make quick-start     - 快速启动（包含所有步骤）"
	@echo ""
	@echo "Docker:"
	@echo "  make docker-build    - 构建 Docker 镜像"
	@echo "  make docker-run      - 运行 Docker 容器"
	@echo ""
	@echo "清理:"
	@echo "  make clean           - 清理临时文件"
	@echo ""

install:
	pip install -r requirements.txt

install-dev:
	pip install -r requirements.txt
	pip install pytest black flake8 mypy

test:
	python -m pytest test_system.py -v

lint:
	flake8 parser vector api --ignore=E501

format:
	black parser vector api *.py

clean:
	rm -rf __pycache__ .pytest_cache .coverage
	rm -rf parser/__pycache__ vector/__pycache__ api/__pycache__
	find . -type f -name "*.pyc" -delete

build-index:
	python build_index.py --preview

run-api:
	python api/main.py

quick-start:
	@bash quick_start.sh

docker-build:
	docker build -t medical-faq-rag:latest .

docker-run:
	docker run -p 8000:8000 -v $(PWD)/data:/app/data medical-faq-rag:latest

# 开发命令
dev-example:
	python examples.py

dev-build-sample:
	python build_index.py --create-sample
