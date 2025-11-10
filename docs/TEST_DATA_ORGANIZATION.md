# 企业级项目测试数据组织方式

## 一、测试数据文件组织原则

### 1. 按功能模块组织（推荐）

**不是**一个接口一个 YAML 文件，而是**按功能模块**组织：

```
test_data/
├── admin/                    # 管理端模块
│   ├── login.yaml           # 登录相关测试数据
│   ├── user_management.yaml  # 用户管理测试数据
│   └── permission.yaml       # 权限管理测试数据
├── user/                     # 用户端模块
│   ├── login.yaml
│   ├── profile.yaml
│   └── order.yaml
└── common/                   # 公共测试数据
    ├── test_users.yaml       # 测试用户数据
    └── config.yaml           # 测试配置
```

### 2. 一个文件包含多个接口的测试数据

一个 YAML 文件可以包含**同一功能模块**下的多个接口测试数据：

```yaml
# test_data/admin/user_management.yaml
# 用户管理模块的所有接口测试数据

# 添加用户接口
add_user_cases:
  - case_name: "添加用户_正常"
    endpoint: "/admin/users"
    method: "POST"
    data:
      name: "张三"
      email: "zhangsan@example.com"
    expected_status: 200

# 更新用户接口
update_user_cases:
  - case_name: "更新用户_正常"
    endpoint: "/admin/users/{id}"
    method: "PUT"
    data:
      name: "李四"
    expected_status: 200

# 删除用户接口
delete_user_cases:
  - case_name: "删除用户_正常"
    endpoint: "/admin/users/{id}"
    method: "DELETE"
    expected_status: 200
```

### 3. 按测试类型组织

也可以按测试类型组织：

```
test_data/
├── smoke/           # 冒烟测试数据
│   ├── admin_smoke.yaml
│   └── user_smoke.yaml
├── regression/       # 回归测试数据
│   ├── admin_regression.yaml
│   └── user_regression.yaml
└── performance/     # 性能测试数据
    └── load_test.yaml
```

## 二、企业级项目最佳实践

### 1. 推荐的组织方式

```
test_data/
├── admin/                    # 管理端
│   ├── auth.yaml            # 认证相关（登录、登出、token刷新）
│   ├── users.yaml           # 用户管理
│   ├── roles.yaml           # 角色管理
│   └── permissions.yaml     # 权限管理
├── api/                      # API接口
│   ├── products.yaml        # 商品接口
│   ├── orders.yaml          # 订单接口
│   └── payments.yaml        # 支付接口
└── common/                   # 公共数据
    ├── test_accounts.yaml    # 测试账号
    └── test_data.yaml        # 通用测试数据
```

### 2. 文件命名规范

- **按模块命名**：`模块名_功能.yaml`，如 `admin_auth.yaml`
- **按接口分组**：`模块名.yaml`，在文件内用键分组，如 `login_cases`, `logout_cases`
- **清晰易懂**：文件名要能清楚表达内容

### 3. 数据文件结构

```yaml
# test_data/admin/auth.yaml
# 管理端认证模块测试数据

# 登录接口测试数据
login_cases:
  - case_name: "正常登录"
    endpoint: "/admin/admins/login"
    ausername: "admin"
    apassword: "123456"
    expected_status: 200
    expected_token: true

# 登出接口测试数据
logout_cases:
  - case_name: "正常登出"
    endpoint: "/admin/admins/logout"
    method: "POST"
    expected_status: 200

# Token刷新接口测试数据
refresh_token_cases:
  - case_name: "刷新Token"
    endpoint: "/admin/admins/refresh"
    method: "POST"
    expected_status: 200
```

## 三、测试代码组织

### 1. 测试文件与数据文件对应

```
tests/
├── api/
│   ├── admin/
│   │   ├── test_auth.py      # 对应 test_data/admin/auth.yaml
│   │   ├── test_users.py     # 对应 test_data/admin/users.yaml
│   │   └── test_roles.py     # 对应 test_data/admin/roles.yaml
│   └── user/
│       ├── test_login.py
│       └── test_profile.py
```

### 2. 测试代码示例

```python
# tests/api/admin/test_auth.py
import pytest
from utils.test_data_loader import test_data_loader

@pytest.mark.api
@pytest.mark.parametrize("case",
                         test_data_loader.get_test_cases("admin/auth.yaml", "login_cases"))
def test_login(api_client, case):
    response = api_client.post(case['endpoint'], json={
        "ausername": case['ausername'],
        "apassword": case['apassword']
    })
    assert response.status_code == case['expected_status']
```

## 四、数据文件大小建议

### 1. 文件大小控制

- **小文件**（< 50 个用例）：一个文件包含多个接口
- **中文件**（50-200 个用例）：一个文件对应一个接口
- **大文件**（> 200 个用例）：按场景拆分，如 `login_success.yaml`, `login_failure.yaml`

### 2. 示例

```yaml
# 小模块：认证相关（登录、登出、刷新token）放在一个文件
test_data/admin/auth.yaml

# 大模块：用户管理按功能拆分
test_data/admin/users_add.yaml
test_data/admin/users_update.yaml
test_data/admin/users_query.yaml
test_data/admin/users_delete.yaml
```

## 五、数据复用和共享

### 1. 公共测试数据

```yaml
# test_data/common/test_accounts.yaml
admin_accounts:
  - username: "admin"
    password: "123456"
    role: "admin"

  - username: "admin2"
    password: "123456"
    role: "admin"

# 在其他文件中引用
# test_data/admin/auth.yaml
login_cases:
  - case_name: "管理员登录"
    ausername: "{{admin_accounts[0].username}}" # 引用公共数据
    apassword: "{{admin_accounts[0].password}}"
```

### 2. 数据继承

```yaml
# 基础用例
base_login_case:
  endpoint: "/admin/admins/login"
  expected_status: 200

# 具体用例继承基础用例
login_cases:
  - <<: *base_login_case
    case_name: "正常登录"
    ausername: "admin"
    apassword: "123456"
```

## 六、总结

### ✅ 推荐做法

1. **按功能模块组织**：同一模块的接口放在一个文件
2. **文件内分组**：用键名区分不同接口（`login_cases`, `logout_cases`）
3. **合理拆分**：大模块按功能拆分，小模块合并
4. **清晰命名**：文件名和键名要清晰易懂

### ❌ 不推荐做法

1. **一个接口一个文件**：文件过多，难以管理
2. **所有数据一个文件**：文件过大，难以维护
3. **随意命名**：文件名不清晰，难以查找

### 📊 组织方式对比

| 方式             | 优点     | 缺点               | 适用场景              |
| ---------------- | -------- | ------------------ | --------------------- |
| 一个接口一个文件 | 清晰独立 | 文件过多           | 接口数量少（< 10 个） |
| 一个模块一个文件 | 便于管理 | 文件可能较大       | **推荐**，大多数场景  |
| 所有数据一个文件 | 集中管理 | 文件过大，难以维护 | 不推荐                |

## 七、实际项目示例

### 示例 1：电商系统

```
test_data/
├── admin/
│   ├── auth.yaml           # 登录、登出
│   ├── products.yaml       # 商品管理（增删改查）
│   ├── orders.yaml         # 订单管理
│   └── users.yaml          # 用户管理
├── api/
│   ├── products.yaml       # 商品浏览、搜索
│   ├── cart.yaml           # 购物车
│   ├── orders.yaml         # 下单、查询订单
│   └── payments.yaml       # 支付
└── common/
    └── test_accounts.yaml  # 测试账号
```

### 示例 2：管理系统

```
test_data/
├── admin/
│   ├── auth.yaml
│   ├── users.yaml
│   ├── roles.yaml
│   └── permissions.yaml
└── common/
    └── test_data.yaml
```

## 八、迁移建议

如果当前是一个接口一个文件，可以逐步合并：

1. **第一步**：按模块创建目录
2. **第二步**：将相关接口的数据文件合并
3. **第三步**：更新测试代码，使用新的数据文件路径
4. **第四步**：删除旧的数据文件
