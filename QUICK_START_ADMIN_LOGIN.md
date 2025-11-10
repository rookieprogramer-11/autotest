# 管理端登录测试快速开始

## 快速运行

### 方式一：使用脚本（最简单）

```bash
# Windows
run_admin_login_test.bat
```

### 方式二：使用 pytest

```bash
# 运行所有管理端登录测试
pytest tests/api/test_admin_login.py -v -s

# 只运行正常登录测试
pytest tests/api/test_admin_login.py::TestAdminLogin::test_admin_login_success -v -s
```

## 测试前准备

### 1. 确保服务已启动

确保管理端服务运行在 `http://localhost:8090`

### 2. 检查配置

确认 `config/config.yaml` 中的基础 URL 正确：

```yaml
environments:
  dev:
    base_url: "http://localhost:8090"
```

### 3. 检查测试数据

确认 `test_data/admin_login_data.yaml` 中的用户名和密码正确：

```yaml
admin_login_cases:
  - case_name: "管理端正常登录"
    ausername: "admin" # 确认用户名
    apassword: "123456" # 确认密码
```

## 测试用例说明

### 1. test_admin_login（数据驱动）

自动运行所有测试场景：

- ✅ 正常登录
- ❌ 错误密码
- ❌ 用户不存在
- ❌ 空用户名
- ❌ 空密码

### 2. test_admin_login_success（单独测试）

专门测试正常登录，获取 token 供后续测试使用。

## 查看测试结果

### 控制台输出

测试运行时会显示：

- 每个测试用例的执行状态
- 响应状态码
- 响应内容（前 200 字符）
- Token 信息（如果登录成功）

### 日志文件

详细日志保存在：`logs/test_YYYY-MM-DD.log`

### HTML 报告

运行完整测试后，查看：`reports/report.html`

## 常见问题

### 问题 1: 连接失败

**错误**: `ConnectionError` 或 `无法连接到服务器`

**解决**:

1. 确认服务是否启动：访问 `http://localhost:8090`
2. 检查防火墙设置
3. 确认端口号是否正确（8090）

### 问题 2: 状态码不匹配

**错误**: `状态码不匹配，期望: 200, 实际: 401`

**解决**:

1. 检查用户名和密码是否正确
2. 查看响应内容，了解实际错误原因
3. 确认接口是否正常工作

### 问题 3: 找不到 token

**错误**: `响应中未找到token字段`

**解决**:

1. 查看实际响应内容，确认 token 字段名
2. 如果 token 在 data 字段中，代码会自动查找
3. 如果字段名不同，需要修改测试代码

## 下一步

测试通过后，可以：

1. **使用 token 进行后续测试**

   ```python
   # 在conftest.py中添加fixture
   @pytest.fixture
   def admin_token(api_client):
       # 登录获取token
       response = api_client.post("/admin/admins/login", json={
           "ausername": "admin",
           "apassword": "123456"
       })
       return response.json().get("token")
   ```

2. **添加更多管理端接口测试**

   - 创建新的测试文件
   - 使用获取的 token 进行认证

3. **扩展测试数据**
   - 在 `admin_login_data.yaml` 中添加更多测试场景

## 相关文档

- 详细说明：`docs/ADMIN_LOGIN_TEST.md`
- 测试数据说明：`test_data/README.md`
- 项目主文档：`README.md`
