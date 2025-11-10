# 测试用例常见问题解答

## Q1: 一个接口有很多测试用例，如何区分？

### 答案：通过 `case_name` 字段区分

在 YAML 文件中，一个接口的多个测试用例放在同一个列表中，每个用例通过 `case_name` 字段区分：

```yaml
login_cases:
  - case_name: "登录_正常_管理员账号" # 用例1：通过case_name区分
    endpoint: "/admin/admins/login"
    ausername: "admin"
    apassword: "123456"
    expected_status: 200

  - case_name: "登录_异常_密码错误" # 用例2：通过case_name区分
    endpoint: "/admin/admins/login"
    ausername: "admin"
    apassword: "wrong_password"
    expected_status: 401

  - case_name: "登录_异常_用户不存在" # 用例3：通过case_name区分
    endpoint: "/admin/admins/login"
    ausername: "not_exist_user"
    apassword: "123456"
    expected_status: 404
```

### 在测试报告中查看

运行测试时，pytest 会显示每个用例的名称：

```bash
pytest tests/api/test_admin_login.py -v

# 输出：
tests/api/test_admin_login.py::test_admin_login[登录_正常_管理员账号] PASSED
tests/api/test_admin_login.py::test_admin_login[登录_异常_密码错误] PASSED
tests/api/test_admin_login.py::test_admin_login[登录_异常_用户不存在] PASSED
```

### 运行特定用例

```bash
# 运行所有用例
pytest tests/api/test_admin_login.py -v

# 运行包含"正常"的用例
pytest tests/api/test_admin_login.py -k "正常" -v

# 运行包含"异常"的用例
pytest tests/api/test_admin_login.py -k "异常" -v

# 运行特定用例
pytest tests/api/test_admin_login.py::test_admin_login[登录_正常_管理员账号] -v
```

## Q2: 用例太多怎么办？

### 方案 1：用注释分组（推荐，< 50 个用例）

```yaml
login_cases:
  # ========== 正常场景 ==========
  - case_name: "登录_正常_管理员账号"
    ...

  # ========== 异常场景 ==========
  - case_name: "登录_异常_密码错误"
    ...

  # ========== 边界场景 ==========
  - case_name: "登录_边界_超长用户名"
    ...
```

### 方案 2：按场景拆分文件（> 50 个用例）

```
test_data/admin/
├── auth_login_success.yaml    # 正常场景（20个用例）
├── auth_login_failure.yaml    # 异常场景（30个用例）
└── auth_login_security.yaml   # 安全测试（10个用例）
```

然后在测试代码中分别加载：

```python
# 正常场景
@pytest.mark.parametrize("case",
                         test_data_loader.get_test_cases("admin/auth_login_success.yaml", "login_cases"))
def test_login_success(api_client, case):
    ...

# 异常场景
@pytest.mark.parametrize("case",
                         test_data_loader.get_test_cases("admin/auth_login_failure.yaml", "login_cases"))
def test_login_failure(api_client, case):
    ...
```

## Q3: 如何快速找到某个用例？

### 方法 1：通过用例名搜索

在 YAML 文件中搜索用例名：

```yaml
# 搜索 "密码错误" 找到相关用例
- case_name: "登录_异常_密码错误"
```

### 方法 2：通过关键字运行

```bash
# 运行所有包含"密码"的用例
pytest tests/api/test_admin_login.py -k "密码" -v
```

### 方法 3：查看测试报告

在 HTML 报告中，用例名会显示在测试结果中。

## Q4: 用例命名有什么规范？

### 推荐格式

```
格式：接口名_场景类型_具体描述

示例：
- 登录_正常_管理员账号
- 登录_异常_密码错误
- 登录_边界_超长用户名
- 登录_安全_SQL注入尝试
```

### 场景类型

- `正常` / `positive`：正常场景
- `异常` / `negative`：异常场景
- `边界` / `boundary`：边界值测试
- `安全` / `security`：安全测试

## Q5: 如何组织多个接口的测试用例？

### 一个文件包含多个接口

```yaml
# test_data/admin/auth.yaml

# 登录接口
login_cases:
  - case_name: "登录_正常_管理员账号"
    endpoint: "/admin/admins/login"
    ...

# 登出接口
logout_cases:
  - case_name: "登出_正常_有效token"
    endpoint: "/admin/admins/logout"
    ...

# Token刷新接口
refresh_token_cases:
  - case_name: "刷新Token_正常_有效token"
    endpoint: "/admin/admins/refresh"
    ...
```

### 测试代码中分别加载

```python
# 登录接口测试
@pytest.mark.parametrize("case",
                         test_data_loader.get_test_cases("admin/auth.yaml", "login_cases"))
def test_login(api_client, case):
    ...

# 登出接口测试
@pytest.mark.parametrize("case",
                         test_data_loader.get_test_cases("admin/auth.yaml", "logout_cases"))
def test_logout(api_client, case):
    ...
```

## 总结

### 关键点

1. **区分方式**：通过 `case_name` 字段区分同一接口的多个用例
2. **查看方式**：在测试报告中查看用例名
3. **筛选方式**：通过关键字、用例名等方式筛选运行
4. **组织方式**：用注释分组，用例多时拆分文件
5. **命名规范**：使用统一的命名格式，便于识别

### 最佳实践

- ✅ 每个用例都有清晰的 `case_name`
- ✅ 使用统一的命名规范
- ✅ 用注释分组，便于查找
- ✅ 用例多时（> 50 个）按场景拆分文件
- ✅ 在测试代码中使用用例名作为测试 ID
