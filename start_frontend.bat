@echo off
REM 医学 FAQ 知识库 - 快速启动脚本 (Windows)

echo.
echo ========================================
echo   医学 FAQ 知识库 - 快速启动
echo ========================================
echo.

REM 检查虚拟环境
if not exist ".venv" (
    echo 创建虚拟环境...
    python -m venv .venv
)

REM 激活虚拟环境
call .venv\Scripts\activate.bat

echo.
echo 第一步: 创建示例 DOCX 文件...
python build_index.py --create-sample

if errorlevel 1 (
    echo.
    echo 错误: 创建示例文件失败
    echo 请检查 Python 环境
    pause
    exit /b 1
)

echo.
echo 第二步: 构建向量索引...
python build_index.py

if errorlevel 1 (
    echo.
    echo 错误: 构建索引失败
    pause
    exit /b 1
)

echo.
echo 第三步: 启动 API 服务...
echo.
echo ========================================
echo   ✓ 服务即将启动
echo   📱 前端页面: http://localhost:8000
echo   📚 API 文档: http://localhost:8000/docs
echo ========================================
echo.
echo 按 CTRL+C 停止服务
echo.

python api/main.py

pause
