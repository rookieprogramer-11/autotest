# 管理端登录接口测试说明

## 接口信息

- **接口地址**: `http://localhost:8090/admin/admins/login`
- **请求方法**: `POST`
- **请求参数**:
  - `ausername`: 用户名（字符串）
  - `apassword`: 密码（字符串）

## 测试用例

### 1. 测试数据文件

测试数据存储在 `test_data/admin_login_data.yaml` 文件中，包含以下测试场景：

- ✅ **正常登录**: 使用正确的用户名和密码
- ❌ **错误密码**: 使用错误的密码
- ❌ **用户不存在**: 使用不存在的用户名
- ❌ **空用户名**: 不提供用户名
- ❌ **空密码**: 不提供密码

### 2. 运行测试

#### 方式一：使用脚本（推荐）

```bash
# Windows
run_admin_login_test.bat
```

#### 方式二：直接使用 pytest

```bash
# 运行所有管理端登录测试
pytest tests/api/test_admin_login.py -v

# 只运行冒烟测试
pytest tests/api/test_admin_login.py -m smoke -v

# 运行单个测试方法
pytest tests/api/test_admin_login.py::TestAdminLogin::test_admin_login_success -v -s
```

### 3. 测试用例说明

#### test_admin_login（数据驱动测试）

使用 `@pytest.mark.parametrize` 实现数据驱动，自动运行所有测试场景：

```python
@pytest.mark.parametrize("login_case", test_data_loader.get_test_cases(...))
def test_admin_login(self, api_client, login_case):
    # 自动使用YAML文件中的每个测试用例
    pass
```

**测试内容：**

- 验证 HTTP 状态码
- 验证响应消息
- 验证 token 是否存在（成功场景）

#### test_admin_login_success（单独测试）

专门测试正常登录场景，获取并返回 token：

```python
def test_admin_login_success(self, api_client):
    # 测试正常登录，获取token
    token = ...  # 返回token供后续测试使用
```

## 配置说明

### 1. 更新基础 URL

如果接口地址不是 `http://localhost:8090`，请修改 `config/config.yaml`：

```yaml
environments:
  dev:
    base_url: "http://localhost:8090" # 修改为实际地址
```

### 2. 更新测试数据

修改 `test_data/admin_login_data.yaml` 中的测试数据：

```yaml
admin_login_cases:
  - case_name: "管理端正常登录"
    ausername: "admin" # 修改为实际用户名
    apassword: "123456" # 修改为实际密码
    expected_status: 200
    expected_message: "登录成功"
    expected_token: true
```

## 测试结果验证

### 成功场景验证

- ✅ HTTP 状态码为 200
- ✅ 响应中包含 token 或 access_token
- ✅ 响应消息包含"登录成功"（如果接口返回）

### 失败场景验证

- ✅ HTTP 状态码符合预期（401/404/400 等）
- ✅ 响应消息包含错误信息（如果接口返回）

## 常见问题

### Q1: 测试失败，提示连接错误？

**A:** 检查：

1. 服务是否启动（`http://localhost:8090`）
2. 基础 URL 配置是否正确
3. 网络连接是否正常

### Q2: 测试失败，提示状态码不匹配？

**A:** 检查：

1. 用户名和密码是否正确
2. 接口是否正常工作
3. 期望的状态码是否合理

### Q3: 如何查看详细的测试日志？

**A:**

- 查看控制台输出（使用 `-s` 参数）
- 查看日志文件：`logs/test_YYYY-MM-DD.log`

### Q4: 如何获取登录后的 token 用于后续测试？

**A:** 使用 `test_admin_login_success` 方法，它会返回 token：

```python
def test_use_token(self, api_client):
    # 先登录获取token
    login_test = TestAdminLogin()
    token = login_test.test_admin_login_success(api_client)

    # 使用token进行后续测试
    api_client.set_auth(token)
    response = api_client.get("/admin/some-endpoint")
```

## 扩展测试

如果需要添加更多测试场景，可以在 `test_data/admin_login_data.yaml` 中添加：

```yaml
admin_login_cases:
  - case_name: "新测试场景"
    ausername: "test_user"
    apassword: "test_password"
    expected_status: 200
    expected_message: "登录成功"
    expected_token: true
```

## 相关文件

- **测试用例**: `tests/api/test_admin_login.py`
- **测试数据**: `test_data/admin_login_data.yaml`
- **配置文件**: `config/config.yaml`
- **工具类**: `utils/test_data_loader.py`, `utils/api_client.py`
