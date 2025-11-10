# 如何区分同一接口的多个测试用例

## 一、问题说明

在一个 YAML 文件中，一个接口可能包含多个测试用例，如何区分它们？

## 二、区分方式

### 1. 通过 `case_name` 字段（主要方式）

每个测试用例都有唯一的 `case_name` 字段，这是区分用例的主要方式：

```yaml
login_cases:
  - case_name: "登录_正常_管理员账号" # 用例1
    endpoint: "/admin/admins/login"
    ausername: "admin"
    apassword: "123456"
    expected_status: 200

  - case_name: "登录_异常_密码错误" # 用例2
    endpoint: "/admin/admins/login"
    ausername: "admin"
    apassword: "wrong_password"
    expected_status: 401

  - case_name: "登录_异常_用户不存在" # 用例3
    endpoint: "/admin/admins/login"
    ausername: "not_exist_user"
    apassword: "123456"
    expected_status: 404
```

### 2. 在测试报告中查看

运行测试时，pytest 会显示每个用例的名称：

```bash
pytest tests/api/test_admin_login.py -v

# 输出示例：
tests/api/test_admin_login.py::test_admin_login[登录_正常_管理员账号] PASSED
tests/api/test_admin_login.py::test_admin_login[登录_异常_密码错误] PASSED
tests/api/test_admin_login.py::test_admin_login[登录_异常_用户不存在] PASSED
```

### 3. 用例命名规范（推荐）

使用统一的命名规范，便于识别：

```
格式：接口名_场景类型_具体描述

示例：
- 登录_正常_管理员账号
- 登录_异常_密码错误
- 登录_边界_超长用户名
- 登录_安全_SQL注入尝试
```

**场景类型分类：**

- `正常` / `positive`：正常场景
- `异常` / `negative`：异常场景
- `边界` / `boundary`：边界值测试
- `安全` / `security`：安全测试

## 三、用例组织方式

### 方式 1：按场景分组（推荐）

在 YAML 文件中用注释分组，清晰明了：

```yaml
login_cases:
  # ========== 正常场景 ==========
  - case_name: "登录_正常_管理员账号"
    ...

  - case_name: "登录_正常_普通管理员"
    ...

  # ========== 异常场景 - 密码错误 ==========
  - case_name: "登录_异常_密码错误"
    ...

  - case_name: "登录_异常_密码为空"
    ...

  # ========== 异常场景 - 用户名错误 ==========
  - case_name: "登录_异常_用户不存在"
    ...

  - case_name: "登录_异常_用户名为空"
    ...
```

### 方式 2：使用 tags 标记

为每个用例添加 tags，便于筛选：

```yaml
login_cases:
  - case_name: "登录_正常_管理员账号"
    tags: ["smoke", "positive"]  # 冒烟测试、正向测试
    ...

  - case_name: "登录_异常_密码错误"
    tags: ["negative", "security"]  # 负向测试、安全测试
    ...
```

### 方式 3：按测试类型拆分文件

如果用例非常多（> 50 个），可以按场景拆分：

```
test_data/admin/
├── auth_login_success.yaml    # 正常场景
├── auth_login_failure.yaml    # 异常场景
└── auth_login_security.yaml   # 安全测试
```

## 四、运行特定用例

### 1. 运行所有用例（默认）

```bash
pytest tests/api/test_admin_login.py -v
```

### 2. 运行单个用例（通过用例名）

```bash
# 运行特定用例
pytest tests/api/test_admin_login.py::test_admin_login[登录_正常_管理员账号] -v
```

### 3. 运行包含关键字的用例

```bash
# 运行所有包含"正常"的用例
pytest tests/api/test_admin_login.py -k "正常" -v

# 运行所有包含"异常"的用例
pytest tests/api/test_admin_login.py -k "异常" -v
```

### 4. 使用标记筛选（如果实现了 tags 功能）

```bash
# 只运行冒烟测试
pytest tests/api/test_admin_login.py -m smoke -v

# 只运行正向测试
pytest tests/api/test_admin_login.py -m positive -v
```

## 五、测试代码中的处理

### 1. 基本用法（自动区分）

pytest 的 `@pytest.mark.parametrize` 会自动为每个用例创建独立的测试：

```python
@pytest.mark.parametrize("case",
                         test_data_loader.get_test_cases("admin_login_data.yaml", "login_cases"))
def test_admin_login(api_client, case):
    """测试管理端登录接口"""
    logger.info(f"执行测试用例: {case.get('case_name')}")  # 显示用例名

    response = api_client.post(
        case.get('endpoint'),
        json={
            "ausername": case.get('ausername'),
            "apassword": case.get('apassword')
        }
    )

    assert response.status_code == case.get('expected_status')
```

### 2. 增强：使用用例名作为测试 ID

```python
@pytest.mark.parametrize("case",
                         test_data_loader.get_test_cases("admin_login_data.yaml", "login_cases"),
                         ids=lambda case: case.get('case_name'))  # 使用用例名作为测试ID
def test_admin_login(api_client, case):
    ...
```

这样在测试报告中会显示用例名而不是参数值。

### 3. 增强：根据 tags 筛选

```python
def pytest_generate_tests(metafunc):
    """根据命令行参数筛选用例"""
    if "case" in metafunc.fixturenames:
        all_cases = test_data_loader.get_test_cases("admin_login_data.yaml", "login_cases")

        # 如果指定了tag，筛选用例
        tag = metafunc.config.getoption("--tag", default=None)
        if tag:
            filtered_cases = [c for c in all_cases if tag in c.get('tags', [])]
            metafunc.parametrize("case", filtered_cases, ids=lambda c: c.get('case_name'))
        else:
            metafunc.parametrize("case", all_cases, ids=lambda c: c.get('case_name'))
```

## 六、实际示例

### 示例：登录接口包含 20 个测试用例

```yaml
# test_data/admin/auth.yaml
login_cases:
  # 正常场景（3个用例）
  - case_name: "登录_正常_管理员账号"
    ...
  - case_name: "登录_正常_普通管理员"
    ...
  - case_name: "登录_正常_超级管理员"
    ...

  # 密码错误场景（5个用例）
  - case_name: "登录_异常_密码错误"
    ...
  - case_name: "登录_异常_密码为空"
    ...
  - case_name: "登录_异常_密码为空格"
    ...
  - case_name: "登录_异常_密码大小写错误"
    ...
  - case_name: "登录_异常_密码包含特殊字符"
    ...

  # 用户名错误场景（5个用例）
  - case_name: "登录_异常_用户不存在"
    ...
  - case_name: "登录_异常_用户名为空"
    ...
  - case_name: "登录_异常_用户名为空格"
    ...
  - case_name: "登录_异常_用户名大小写错误"
    ...
  - case_name: "登录_异常_用户名包含特殊字符"
    ...

  # 边界场景（4个用例）
  - case_name: "登录_边界_超长用户名"
    ...
  - case_name: "登录_边界_超长密码"
    ...
  - case_name: "登录_边界_最短用户名"
    ...
  - case_name: "登录_边界_最短密码"
    ...

  # 安全场景（3个用例）
  - case_name: "登录_安全_SQL注入尝试"
    ...
  - case_name: "登录_安全_XSS尝试"
    ...
  - case_name: "登录_安全_暴力破解尝试"
    ...
```

### 运行示例

```bash
# 运行所有用例（20个）
pytest tests/api/test_admin_login.py -v

# 只运行正常场景（3个）
pytest tests/api/test_admin_login.py -k "正常" -v

# 只运行异常场景（10个）
pytest tests/api/test_admin_login.py -k "异常" -v

# 只运行安全测试（3个）
pytest tests/api/test_admin_login.py -k "安全" -v

# 运行特定用例
pytest tests/api/test_admin_login.py::test_admin_login[登录_正常_管理员账号] -v
```

## 七、最佳实践

### 1. 用例命名规范

- ✅ **清晰描述**：用例名要能清楚表达测试场景
- ✅ **统一格式**：使用统一的命名格式
- ✅ **包含关键信息**：场景类型、具体描述

### 2. 用例组织

- ✅ **按场景分组**：用注释分组，便于查找
- ✅ **合理数量**：一个接口建议 10-50 个用例
- ✅ **超过 50 个拆分**：如果用例太多，按场景拆分文件

### 3. 用例区分

- ✅ **主要方式**：通过 `case_name` 字段
- ✅ **辅助方式**：使用 `tags` 标记
- ✅ **测试报告**：在报告中查看用例名

## 八、总结

### 如何区分同一接口的多个测试用例？

1. **主要方式**：通过 `case_name` 字段，每个用例都有唯一的名称
2. **测试报告**：pytest 会在报告中显示每个用例的名称
3. **运行筛选**：可以通过用例名、关键字、标记等方式筛选运行
4. **命名规范**：使用统一的命名规范，便于识别和管理

### 关键点

- ✅ 一个接口的多个用例放在同一个列表中
- ✅ 每个用例通过 `case_name` 区分
- ✅ 用例名要清晰描述测试场景
- ✅ 可以通过关键字筛选运行特定用例
