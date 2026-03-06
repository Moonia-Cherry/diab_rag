@echo off
REM 快速启动脚本 (Windows)

setlocal enabledelayedexpansion

echo.
echo ============================================================
echo.医学 FAQ 知识库系统 - 快速启动
echo ============================================================
echo.

REM 检查 Python 版本
echo [检查] Python 版本...
python --version
if errorlevel 1 (
    echo.  错误: 未找到 Python，请先安装 Python 3.10+
    pause
    exit /b 1
)

REM 创建虚拟环境（如果不存在）
if not exist "venv" (
    echo.
    echo [创建] Python 虚拟环境...
    python -m venv venv
    echo.  ✓ 虚拟环境已创建
)

REM 激活虚拟环境
echo.
echo [激活] 虚拟环境...
call venv\Scripts\activate.bat

REM 安装依赖
echo.
echo [安装] 项目依赖...
pip install -q -r requirements.txt
if errorlevel 1 (
    echo.  错误: 安装依赖失败
    pause
    exit /b 1
)
echo.  ✓ 依赖安装完成

REM 创建示例数据
if not exist "data\faq.docx" (
    echo.
    echo [创建] 示例 DOCX 文件...
    python build_index.py --create-sample
    echo.  ✓ 示例文件已创建
)

REM 构建向量索引
if not exist "data\vector_index.index" (
    echo.
    echo [构建] 向量索引...
    python build_index.py --preview
    echo.  ✓ 向量索引已构建
)

REM 启动 API 服务
echo.
echo ============================================================
echo ✓ 所有步骤完成！
echo ============================================================
echo.
echo 启动 API 服务...
echo   访问地址: http://localhost:8000
echo   API 文档: http://localhost:8000/docs
echo   Redoc: http://localhost:8000/redoc
echo.
echo 按 Ctrl+C 停止服务
echo.

python api/main.py

pause
