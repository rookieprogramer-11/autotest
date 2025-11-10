# 快速开始指南

## 第一步：安装依赖

```bash
# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt
```

## 第二步：配置环境

1. 编辑 `config/config.yaml`，根据你的实际环境修改配置
2. 可选：创建 `.env` 文件设置环境变量

## 第三步：运行测试

### 方式一：使用脚本（推荐）

**Windows:**

```bash
run_tests.bat
```

**Linux/Mac:**

```bash
chmod +x run_tests.sh
./run_tests.sh
```

### 方式二：直接使用 pytest

```bash
# 运行所有测试
pytest

# 运行单元测试
pytest -m unit

# 运行API测试
pytest -m api

# 运行冒烟测试
pytest -m smoke

# 并行运行
pytest -n auto
```

## 查看测试报告

测试完成后，可以在以下位置查看报告：

- **HTML 报告**: `reports/report.html`
- **覆盖率报告**: `reports/coverage/index.html`
- **Allure 报告**:
  ```bash
  allure serve reports/allure-results
  ```
- **日志文件**: `logs/test_YYYY-MM-DD.log`

## 常用命令

```bash
# 运行指定测试文件
pytest tests/unit/test_utils.py

# 运行指定测试类
pytest tests/unit/test_utils.py::TestDataGenerator

# 运行指定测试方法
pytest tests/unit/test_utils.py::TestDataGenerator::test_random_string

# 显示详细输出
pytest -v

# 显示打印语句
pytest -s

# 只运行失败的测试
pytest --lf

# 运行失败后停止
pytest -x

# 生成覆盖率报告
pytest --cov=. --cov-report=html
```

## 下一步

- 查看 `README.md` 了解详细文档
- 查看 `tests/` 目录下的示例测试用例
- 根据项目需求添加更多测试用例
