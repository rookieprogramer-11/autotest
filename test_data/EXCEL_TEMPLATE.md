# Excel 测试数据模板说明

## 如何创建 Excel 测试数据文件

### 步骤 1：创建 Excel 文件

在 `test_data/` 目录下创建 Excel 文件，例如：`login_data.xlsx`

### 步骤 2：设计表格结构

Excel 文件的第一行应该是列名（字段名），后续行是测试数据。

### 示例：登录测试数据

| case_name          | username       | password       | expected_status | expected_message | expected_token |
| ------------------ | -------------- | -------------- | --------------- | ---------------- | -------------- |
| 正常登录\_管理员   | admin          | admin123       | 200             | 登录成功         | true           |
| 正常登录\_普通用户 | user001        | user123        | 200             | 登录成功         | true           |
| 错误密码           | admin          | wrong_password | 401             | 密码错误         | false          |
| 用户不存在         | not_exist_user | any_password   | 404             | 用户不存在       | false          |
| 空用户名           |                | admin123       | 400             | 用户名不能为空   | false          |
| 空密码             | admin          |                | 400             | 密码不能为空     | false          |

### 示例：添加数据测试用例

| case_name            | name | email                | phone       | age | expected_status | verify_method | verify_endpoint |
| -------------------- | ---- | -------------------- | ----------- | --- | --------------- | ------------- | --------------- |
| 添加用户\_正常       | 张三 | zhangsan@example.com | 13800138001 | 25  | 200             | api           | /api/users      |
| 添加用户\_数据库验证 | 李四 | lisi@example.com     | 13800138002 | 30  | 200             | database      |                 |

### 在代码中使用 Excel 数据

```python
from utils.test_data_loader import test_data_loader

# 加载Excel数据
login_cases = test_data_loader.load_excel("login_data.xlsx", sheet_name="登录用例")

# 在测试中使用
@pytest.mark.parametrize("case", login_cases)
def test_login(api_client, case):
    response = api_client.post("/api/login", json={
        "username": case["username"],
        "password": case["password"]
    })
    assert response.status_code == case["expected_status"]
```

## 注意事项

1. **工作表名称**：如果 Excel 文件有多个工作表，需要在代码中指定 `sheet_name` 参数
2. **数据类型**：Excel 中的数字会自动转换为 Python 的数字类型，文本保持字符串
3. **空值处理**：Excel 中的空单元格会被转换为 `None`
4. **列名**：列名会作为字典的键，建议使用英文和下划线（如：`case_name`）

## YAML vs Excel 选择建议

- **使用 YAML**：适合复杂嵌套结构、需要版本控制、开发人员维护
- **使用 Excel**：适合大量数据、非技术人员维护、需要批量编辑
