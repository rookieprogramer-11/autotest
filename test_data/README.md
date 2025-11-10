# 测试数据说明

## 数据文件格式

本项目支持两种测试数据格式：

### 1. YAML 格式（推荐）

**优点：**

- 易读易写
- 支持嵌套结构
- 版本控制友好
- 适合复杂数据结构

**示例：** `login_data.yaml`, `api_test_data.yaml`

### 2. Excel 格式

**优点：**

- 非技术人员友好
- 适合大量数据
- 易于批量编辑

**示例：** `login_data.xlsx`

## 使用方式

### 在测试中使用 YAML 数据

```python
from utils.test_data_loader import test_data_loader

# 加载登录测试数据
login_cases = test_data_loader.get_login_data()

# 加载自定义测试数据
test_cases = test_data_loader.get_test_cases("api_test_data.yaml", "add_data_cases")
```

### 在测试中使用 Excel 数据

```python
from utils.test_data_loader import test_data_loader

# 加载Excel数据
excel_data = test_data_loader.load_excel("test_data.xlsx", sheet_name="登录用例")
```

### 数据驱动测试示例

```python
import pytest
from utils.test_data_loader import test_data_loader

@pytest.mark.parametrize("case", test_data_loader.get_login_data())
def test_login(api_client, case):
    response = api_client.post("/api/login", json={
        "username": case["username"],
        "password": case["password"]
    })
    assert response.status_code == case["expected_status"]
```

## Excel 文件结构示例

创建 Excel 文件时，建议使用以下结构：

| case_name  | username | password | expected_status | expected_message |
| ---------- | -------- | -------- | --------------- | ---------------- |
| 正常登录   | admin    | admin123 | 200             | 登录成功         |
| 错误密码   | admin    | wrong    | 401             | 密码错误         |
| 用户不存在 | notexist | any      | 404             | 用户不存在       |

第一行作为列名（字段名），后续行作为测试数据。

## 数据文件位置

所有测试数据文件应放在 `test_data/` 目录下。

## 注意事项

1. **敏感信息**：不要在测试数据文件中存储真实的敏感信息（如生产环境密码）
2. **数据隔离**：不同环境的测试数据应分开管理
3. **数据清理**：测试后及时清理测试数据，避免影响后续测试
4. **版本控制**：测试数据文件应纳入版本控制，但敏感信息应使用环境变量或配置文件
