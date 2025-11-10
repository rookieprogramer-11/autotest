# 测试数据管理和结果验证使用指南

## 一、测试数据管理

### 1.1 为什么需要测试数据管理？

**问题：** 硬编码的测试数据存在以下问题：

- 修改测试数据需要修改代码
- 难以维护大量测试用例
- 非技术人员无法参与测试数据维护
- 不同环境需要不同的测试数据

**解决方案：** 使用外部文件（YAML/Excel）管理测试数据

### 1.2 YAML 格式（推荐）

#### 创建测试数据文件

在 `test_data/` 目录下创建 YAML 文件，例如 `login_data.yaml`：

```yaml
login_cases:
  - case_name: "正常登录_管理员"
    username: "admin"
    password: "admin123"
    expected_status: 200
    expected_message: "登录成功"
    expected_token: true

  - case_name: "错误密码"
    username: "admin"
    password: "wrong_password"
    expected_status: 401
    expected_message: "密码错误"
    expected_token: false
```

#### 在测试中使用

```python
import pytest
from utils.test_data_loader import test_data_loader

@pytest.mark.api
@pytest.mark.parametrize("login_case", test_data_loader.get_login_data())
def test_login(api_client, login_case):
    response = api_client.post("/api/login", json={
        "username": login_case["username"],
        "password": login_case["password"]
    })

    assert response.status_code == login_case["expected_status"]

    if login_case.get("expected_token"):
        assert "token" in response.json()
```

### 1.3 Excel 格式

#### 创建 Excel 文件

在 `test_data/` 目录下创建 Excel 文件，第一行为列名：

| case_name | username | password | expected_status | expected_message |
| --------- | -------- | -------- | --------------- | ---------------- |
| 正常登录  | admin    | admin123 | 200             | 登录成功         |
| 错误密码  | admin    | wrong    | 401             | 密码错误         |

#### 在测试中使用

```python
from utils.test_data_loader import test_data_loader

# 加载Excel数据
login_cases = test_data_loader.load_excel("login_data.xlsx", sheet_name="登录用例")

@pytest.mark.parametrize("case", login_cases)
def test_login(api_client, case):
    # 使用 case 中的数据
    pass
```

### 1.4 选择建议

- **YAML**：适合开发人员，支持复杂嵌套结构，版本控制友好
- **Excel**：适合非技术人员，易于批量编辑大量数据

## 二、测试结果验证

### 2.1 为什么需要结果验证？

**场景：** 调用添加接口后，如何验证数据是否正确添加？

**两种验证方式：**

1. **API 验证**（推荐）：调用查询接口验证

   - ✅ 更接近用户行为
   - ✅ 验证完整的业务流程
   - ✅ 不依赖数据库访问权限

2. **数据库验证**：直接查询数据库验证
   - ✅ 更直接快速
   - ✅ 可以验证数据库层面的数据
   - ❌ 需要数据库访问权限

### 2.2 API 验证示例

```python
from utils.test_validator import TestValidator

def test_add_user_with_api_verification(api_client, db_client):
    # 1. 调用添加接口
    test_data = {"name": "张三", "email": "zhangsan@example.com"}
    response = api_client.post("/api/users", json=test_data)
    assert response.status_code == 200

    # 2. 通过API查询验证
    validator = TestValidator(api_client=api_client, db_client=db_client)

    verify_result = validator.verify_by_api(
        endpoint="/api/users",
        method="GET",
        params={"email": "zhangsan@example.com"},
        expected_data=test_data,
        expected_fields=["name", "email", "phone"]
    )

    assert verify_result['success'], f"验证失败: {verify_result['message']}"
    print(f"验证到的数据: {verify_result['actual_data']}")
```

### 2.3 数据库验证示例

```python
def test_add_user_with_db_verification(api_client, db_client):
    # 1. 调用添加接口
    test_data = {"name": "张三", "email": "zhangsan@example.com"}
    response = api_client.post("/api/users", json=test_data)
    assert response.status_code == 200

    # 2. 通过数据库验证
    validator = TestValidator(api_client=api_client, db_client=db_client)

    verify_result = validator.verify_by_database(
        sql="SELECT * FROM users WHERE email = 'zhangsan@example.com'",
        expected_data=test_data,
        expected_count=1
    )

    assert verify_result['success'], f"验证失败: {verify_result['message']}"
    print(f"验证到的数据: {verify_result['actual_data']}")
```

### 2.4 在 YAML 中配置验证方式

```yaml
add_data_cases:
  - case_name: "添加用户_API验证"
    data:
      name: "张三"
      email: "zhangsan@example.com"
    expected_status: 200
    verify_method: "api" # 使用API验证
    verify_endpoint: "/api/users"
    verify_params:
      email: "zhangsan@example.com"

  - case_name: "添加用户_数据库验证"
    data:
      name: "李四"
      email: "lisi@example.com"
    expected_status: 200
    verify_method: "database" # 使用数据库验证
    verify_sql: "SELECT * FROM users WHERE email = 'lisi@example.com'"
```

## 三、完整示例

### 3.1 登录测试（数据驱动）

**测试数据文件：** `test_data/login_data.yaml`

**测试代码：** `tests/api/test_login.py`

```python
@pytest.mark.parametrize("login_case", test_data_loader.get_login_data())
def test_login(api_client, login_case):
    # 使用YAML中的数据
    response = api_client.post("/api/login", json={
        "username": login_case["username"],
        "password": login_case["password"]
    })
    # 验证结果
    assert response.status_code == login_case["expected_status"]
```

### 3.2 添加数据测试（带验证）

**测试数据文件：** `test_data/api_test_data.yaml`

**测试代码：** `tests/api/test_data_operations.py`

```python
@pytest.mark.parametrize("add_case", test_data_loader.get_test_cases("api_test_data.yaml", "add_data_cases"))
def test_add_data_with_verification(api_client, db_client, add_case):
    # 1. 调用添加接口
    response = api_client.post("/api/users", json=add_case["data"])

    # 2. 根据配置的验证方式验证结果
    validator = TestValidator(api_client=api_client, db_client=db_client)

    if add_case["verify_method"] == "api":
        result = validator.verify_by_api(...)
    elif add_case["verify_method"] == "database":
        result = validator.verify_by_database(...)

    assert result['success']
```

## 四、最佳实践

1. **测试数据管理**

   - ✅ 使用 YAML 或 Excel 文件，避免硬编码
   - ✅ 按功能模块组织测试数据文件
   - ✅ 使用清晰的用例名称和字段名

2. **结果验证**

   - ✅ 优先使用 API 验证（更接近用户行为）
   - ✅ 必要时使用数据库验证（更直接）
   - ✅ 在测试数据中配置验证方式，提高灵活性

3. **测试组织**
   - ✅ 使用数据驱动减少重复代码
   - ✅ 每个测试用例独立，及时清理数据
   - ✅ 合理使用测试标记分类测试

## 五、常见问题

### Q1: YAML 和 Excel 可以混用吗？

A: 可以，在同一个项目中可以同时使用 YAML 和 Excel，根据场景选择。

### Q2: 如何切换验证方式？

A: 在测试数据文件中配置 `verify_method` 字段，或在代码中根据条件选择。

### Q3: 数据库验证需要什么权限？

A: 需要数据库的 SELECT 权限，建议使用只读账号。

### Q4: 如何处理敏感信息（如密码）？

A: 使用环境变量或配置文件，不要直接写在测试数据文件中。
