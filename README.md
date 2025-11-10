# 企业级 Python Pytest 自动化测试项目

## 项目简介

这是一个基于 Python 和 Pytest 的企业级自动化测试框架，提供了完整的测试基础设施，包括单元测试、集成测试、API 测试等功能。

## 项目结构

```
eneterprise/
├── config/                 # 配置文件目录
│   ├── __init__.py
│   └── config.yaml        # 测试环境配置
├── utils/                  # 工具类目录
│   ├── __init__.py
│   ├── logger.py          # 日志工具
│   ├── config_loader.py   # 配置加载器
│   ├── api_client.py      # API客户端
│   ├── database.py        # 数据库工具
│   └── data_generator.py  # 数据生成器
├── tests/                  # 测试目录
│   ├── __init__.py
│   ├── conftest.py        # pytest配置文件
│   ├── unit/              # 单元测试
│   │   ├── __init__.py
│   │   └── test_utils.py
│   ├── integration/       # 集成测试
│   │   ├── __init__.py
│   │   └── test_database.py
│   └── api/               # API测试
│       ├── __init__.py
│       └── test_api_basic.py
├── reports/               # 测试报告目录（自动生成）
├── logs/                  # 日志目录（自动生成）
├── requirements.txt       # 项目依赖
├── pytest.ini            # pytest配置文件
├── .gitignore            # Git忽略文件
└── README.md             # 项目文档
```

## 快速开始

### 1. 环境准备

- Python 3.8+
- pip 包管理器

### 2. 安装依赖

```bash
# 创建虚拟环境（推荐）
python -m venv venv

# 激活虚拟环境
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt
```

### 3. 配置环境

1. 复制并编辑配置文件 `config/config.yaml`，根据实际环境修改配置
2. 可选：创建 `.env` 文件设置环境变量（如 `TEST_ENV=dev`）

### 4. 运行测试

```bash
# 运行所有测试
pytest

# 运行指定标记的测试
pytest -m smoke          # 运行冒烟测试
pytest -m unit           # 运行单元测试
pytest -m integration    # 运行集成测试
pytest -m api            # 运行API测试

# 并行运行测试
pytest -n auto

# 生成HTML报告
pytest --html=reports/report.html

# 生成Allure报告
pytest --alluredir=reports/allure-results
allure serve reports/allure-results
```

## 功能特性

### 1. 测试框架

- ✅ 基于 Pytest 的测试框架
- ✅ 支持参数化和数据驱动
- ✅ 支持测试标记和分类
- ✅ 支持并行测试执行
- ✅ 支持失败重试机制

### 2. 工具类

- ✅ **日志工具**：统一的日志记录，支持文件和控制台输出
- ✅ **配置管理**：灵活的配置加载，支持多环境配置
- ✅ **API 客户端**：封装 HTTP 请求，支持重试和超时
- ✅ **数据库工具**：数据库连接和操作封装
- ✅ **数据生成器**：快速生成测试数据
- ✅ **测试数据加载器**：支持从 YAML 和 Excel 文件加载测试数据
- ✅ **测试结果验证器**：支持通过 API 或数据库验证测试结果

### 3. 测试报告

- ✅ HTML 测试报告
- ✅ Allure 测试报告
- ✅ 代码覆盖率报告
- ✅ JUnit XML 报告

### 4. 测试类型

- ✅ 单元测试
- ✅ 集成测试
- ✅ API 测试
- ✅ 数据库测试

## 测试标记

项目定义了以下测试标记：

- `@pytest.mark.unit` - 单元测试
- `@pytest.mark.integration` - 集成测试
- `@pytest.mark.api` - API 测试
- `@pytest.mark.ui` - UI 测试
- `@pytest.mark.smoke` - 冒烟测试
- `@pytest.mark.regression` - 回归测试
- `@pytest.mark.slow` - 慢速测试
- `@pytest.mark.critical` - 关键测试

## 使用示例

### 编写单元测试

```python
import pytest
from utils.data_generator import DataGenerator

@pytest.mark.unit
def test_random_string():
    result = DataGenerator.random_string(10)
    assert len(result) == 10
```

### 编写 API 测试（数据驱动）

```python
import pytest
from utils.test_data_loader import test_data_loader

@pytest.mark.api
@pytest.mark.smoke
@pytest.mark.parametrize("login_case", test_data_loader.get_login_data())
def test_user_login(api_client, login_case):
    """使用YAML文件中的测试数据"""
    response = api_client.post("/api/login", json={
        "username": login_case["username"],
        "password": login_case["password"]
    })
    assert response.status_code == login_case["expected_status"]
    if login_case.get("expected_token"):
        assert "token" in response.json()
```

### 编写 API 测试（带结果验证）

```python
import pytest
from utils.test_validator import TestValidator

@pytest.mark.api
def test_add_user_with_verification(api_client, db_client):
    """添加用户后验证数据"""
    # 1. 调用添加接口
    test_data = {"name": "张三", "email": "zhangsan@example.com"}
    response = api_client.post("/api/users", json=test_data)
    assert response.status_code == 200

    # 2. 验证数据（两种方式）
    validator = TestValidator(api_client=api_client, db_client=db_client)

    # 方式1: 通过API查询验证（推荐）
    verify_result = validator.verify_by_api(
        endpoint="/api/users",
        params={"email": "zhangsan@example.com"},
        expected_data=test_data
    )
    assert verify_result['success']

    # 方式2: 通过数据库验证
    verify_result = validator.verify_by_database(
        sql="SELECT * FROM users WHERE email = 'zhangsan@example.com'",
        expected_data=test_data
    )
    assert verify_result['success']
```

### 编写数据库测试

```python
import pytest

@pytest.mark.integration
def test_query_user(db_client):
    result = db_client.execute_query(
        "SELECT * FROM users WHERE id = %s",
        (1,)
    )
    assert len(result) > 0
```

## 配置说明

### 环境变量

- `TEST_ENV`: 指定测试环境（dev/test/prod），默认从配置文件读取

### 配置文件

`config/config.yaml` 包含以下配置：

- 环境配置（dev/test/prod）
- 数据库配置
- API 配置
- 测试配置
- 日志配置

## 持续集成

### GitHub Actions 示例

```yaml
name: Tests
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: "3.8"
      - name: Install dependencies
        run: |
          pip install -r requirements.txt
      - name: Run tests
        run: |
          pytest --junit-xml=reports/junit.xml
```

## 测试数据管理

### YAML 格式（推荐）

测试数据存储在 `test_data/` 目录下的 YAML 文件中，支持复杂的数据结构：

```yaml
login_cases:
  - case_name: "正常登录"
    username: "admin"
    password: "admin123"
    expected_status: 200
```

### Excel 格式

也支持从 Excel 文件读取测试数据，适合非技术人员维护：

```python
from utils.test_data_loader import test_data_loader
cases = test_data_loader.load_excel("test_data.xlsx", sheet_name="登录用例")
```

### 数据驱动测试

使用 `@pytest.mark.parametrize` 实现数据驱动：

```python
@pytest.mark.parametrize("case", test_data_loader.get_login_data())
def test_login(api_client, case):
    # 使用 case 中的数据
    pass
```

## 测试结果验证

### API 验证（推荐）

优先使用 API 查询接口验证，更接近用户行为：

```python
validator = TestValidator(api_client=api_client)
result = validator.verify_by_api(
    endpoint="/api/users",
    params={"id": 1},
    expected_data={"name": "张三"}
)
```

### 数据库验证

直接查询数据库验证，更直接但需要数据库访问权限：

```python
validator = TestValidator(db_client=db_client)
result = validator.verify_by_database(
    sql="SELECT * FROM users WHERE id = 1",
    expected_data={"name": "张三"}
)
```

**选择建议：**

- **API 验证**：优先使用，更接近真实用户场景
- **数据库验证**：当 API 查询接口不可用或需要验证数据库层面的数据时使用

## 最佳实践

1. **测试组织**：按功能模块组织测试文件
2. **测试命名**：使用清晰的测试函数和类名
3. **测试数据**：使用 YAML 或 Excel 文件管理测试数据，避免硬编码
4. **数据驱动**：使用参数化实现数据驱动测试，提高测试覆盖率
5. **结果验证**：优先使用 API 验证，必要时使用数据库验证
6. **测试隔离**：确保测试之间相互独立，及时清理测试数据
7. **错误处理**：合理使用异常处理和断言
8. **日志记录**：在关键步骤记录日志
9. **测试标记**：合理使用测试标记分类测试

## 常见问题

### Q: 如何切换测试环境？

A: 设置环境变量 `TEST_ENV=test` 或修改 `config/config.yaml` 中的默认环境。

### Q: 如何查看测试日志？

A: 日志文件保存在 `logs/` 目录下，按日期自动分割。

### Q: 如何生成覆盖率报告？

A: 运行 `pytest --cov=. --cov-report=html`，报告在 `reports/coverage/` 目录。

## 贡献指南

1. Fork 本项目
2. 创建特性分支
3. 提交更改
4. 推送到分支
5. 创建 Pull Request

## 许可证

MIT License

## 联系方式

如有问题或建议，请提交 Issue 或 Pull Request。
