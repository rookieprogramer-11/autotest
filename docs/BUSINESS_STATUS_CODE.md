# 业务状态码说明

## 接口响应格式

### 常见的两种状态码

1. **HTTP 状态码**：表示请求是否成功到达服务器

   - 200：请求成功到达服务器
   - 401：未授权
   - 404：未找到
   - 500：服务器错误

2. **业务状态码**：表示业务逻辑是否成功（在响应体中）
   - 1：业务成功
   - 0：业务失败

### 接口响应格式示例

#### 成功响应

```json
{
  "code": 1,
  "message": "登录成功",
  "data": {
    "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
    "user": {
      "id": 1,
      "username": "admin"
    }
  }
}
```

#### 失败响应

```json
{
  "code": 0,
  "message": "密码错误",
  "data": null
}
```

## 测试代码逻辑

### 验证步骤

1. **验证 HTTP 状态码**：通常应该是 200（请求成功到达服务器）
2. **验证业务状态码**：从响应体中获取（code/status/result 字段）
3. **验证业务数据**：如果业务成功，验证返回的数据

### 当前测试代码

```python
# 1. 验证HTTP状态码（应该是200）
assert response.status_code == 200

# 2. 解析响应体
response_data = response.json()

# 3. 获取业务状态码（从多个可能的字段中获取）
business_code = (
    response_data.get('code') or
    response_data.get('status') or
    response_data.get('result') or
    response_data.get('success')
)

# 4. 验证业务状态码
assert business_code == expected_code  # expected_code来自YAML配置
```

## 测试数据配置

在 YAML 文件中配置业务状态码：

```yaml
admin_login_cases:
  # 正常登录
  - case_name: "管理端正常登录"
    expected_status: 1 # 业务状态码：1=成功

  # 错误密码
  - case_name: "管理端错误密码"
    expected_status: 0 # 业务状态码：0=失败
```

## 常见响应格式

### 格式 1：code 字段

```json
{
  "code": 1,
  "message": "成功",
  "data": {...}
}
```

### 格式 2：status 字段

```json
{
  "status": 1,
  "msg": "成功",
  "data": {...}
}
```

### 格式 3：result 字段

```json
{
  "result": 1,
  "message": "成功",
  "data": {...}
}
```

### 格式 4：success 字段

```json
{
  "success": true,
  "code": 1,
  "data": {...}
}
```

## 如果响应格式不同

如果接口的响应格式不在上述常见格式中，需要修改测试代码中的字段名：

```python
# 修改这里，根据实际响应格式调整
business_code = response_data.get('你的字段名')
```

## 测试结果判断

### 正常登录用例

- HTTP 状态码：200 ✅
- 业务状态码：1 ✅
- 包含 token：是 ✅
- **结果：测试通过（PASSED）**

### 错误密码用例

- HTTP 状态码：200 ✅（请求成功到达服务器）
- 业务状态码：0 ✅（业务逻辑正确拒绝）
- **结果：测试通过（PASSED）**

### 如果错误密码返回 1

- HTTP 状态码：200 ✅
- 业务状态码：1 ❌（应该是 0）
- **结果：测试失败（FAILED）**（接口有安全漏洞）
