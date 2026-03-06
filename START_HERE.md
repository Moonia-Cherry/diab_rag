# 医学 FAQ 知识库系统 - 30 秒快速开始

> 如果您只有 30 秒，请按照这个步骤操作

## 3 步启动系统

### 第 1 步: 安装依赖 (2 分钟)

```bash
pip install -r requirements.txt
```

### 第 2 步: 创建数据和索引 (2 分钟)

```bash
# 创建示例 DOCX 文件
python build_index.py --create-sample

# 构建向量索引
python build_index.py
```

### 第 3 步: 启动 API (30 秒)

```bash
python api/main.py
```

完成！现在 API 在 `http://localhost:8000` 运行

---

## 在另一个终端测试

```bash
# 方式 1: 交互模式
python test_api.py interactive

# 方式 2: 运行测试
python test_api.py test

# 方式 3: 使用 curl
curl -X POST "http://localhost:8000/ask" \
  -H "Content-Type: application/json" \
  -d '{"question": "血糖低了怎么办？", "k": 3}'
```

---

## API 访问地址

- **API 端点**: http://localhost:8000/ask
- **API 文档**: http://localhost:8000/docs
- **API 测试**: http://localhost:8000/redoc

---

## 常见问题速解

| 问题 | 解决 |
|-----|------|
| 模块未找到 | `pip install -r requirements.txt` |
| 端口被占用 | 修改 api/main.py 中的端口 |
| 数据不存在 | 运行 `python build_index.py --create-sample` |
| 搜索无结果 | 等待向量索引构建完成 |

---

## 想要更深入了解？

- 📖 查看 [README.md](README.md) 完整文档
- 🏗 查看 [ARCHITECTURE.md](ARCHITECTURE.md) 架构设计
- 📚 查看 [QUICKSTART.md](QUICKSTART.md) 快速参考
- 🚀 查看 [DEPLOYMENT.md](DEPLOYMENT.md) 部署指南

---

## 一键启动 (可选)

```bash
# Linux/Mac
bash quick_start.sh

# Windows
quick_start.bat
```

---

**就这么简单！祝您使用愉快！** 🎉
