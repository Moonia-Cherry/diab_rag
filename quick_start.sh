#!/bin/bash
# 快速启动脚本

set -e

echo "============================================================"
echo "医学 FAQ 知识库系统 - 快速启动"
echo "============================================================"

# 检查 Python 版本
echo ""
echo "[检查] Python 版本..."
python_version=$(python --version 2>&1 | awk '{print $2}')
echo "  Python 版本: $python_version"

# 创建虚拟环境（如果不存在）
if [ ! -d "venv" ]; then
    echo ""
    echo "[创建] Python 虚拟环境..."
    python -m venv venv
    echo "  ✓ 虚拟环境已创建"
fi

# 激活虚拟环境
echo ""
echo "[激活] 虚拟环境..."
source venv/bin/activate || . venv/Scripts/activate 2>/dev/null || echo "  提示: Windows 用户请运行 venv\Scripts\activate"

# 安装依赖
echo ""
echo "[安装] 项目依赖..."
pip install -q -r requirements.txt
echo "  ✓ 依赖安装完成"

# 创建示例数据
if [ ! -f "data/faq.docx" ]; then
    echo ""
    echo "[创建] 示例 DOCX 文件..."
    python build_index.py --create-sample
    echo "  ✓ 示例文件已创建"
fi

# 构建向量索引
if [ ! -f "data/vector_index.index" ]; then
    echo ""
    echo "[构建] 向量索引..."
    python build_index.py --preview
    echo "  ✓ 向量索引已构建"
fi

# 启动 API 服务
echo ""
echo "============================================================"
echo "✓ 所有步骤完成！"
echo "============================================================"
echo ""
echo "启动 API 服务..."
echo "  访问地址: http://localhost:8000"
echo "  API 文档: http://localhost:8000/docs"
echo "  Redoc: http://localhost:8000/redoc"
echo ""
echo "按 Ctrl+C 停止服务"
echo ""

python api/main.py
