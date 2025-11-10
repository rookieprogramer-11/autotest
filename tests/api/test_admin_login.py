# 本代码由Cursor生成
"""
API测试 - 管理端登录接口测试
功能：测试管理端登录接口，从YAML文件读取测试数据
参数：无
返回：测试结果
"""
import pytest
from utils.test_data_loader import test_data_loader
from utils.logger import get_logger

logger = get_logger(__name__)


@pytest.mark.api
@pytest.mark.parametrize("case", 
                         test_data_loader.get_test_cases("admin_login_data.yaml", "admin_login_cases"),
                         ids=lambda case: case.get('case_name', '未知用例'))  # 使用用例名作为测试ID
def test_admin_login(api_client, case):
    """
    测试管理端登录接口（数据驱动）
    功能：使用YAML文件中的测试数据测试管理端登录接口
    参数：
        api_client: API客户端fixture
        case: 测试用例数据（从YAML文件加载）
    返回：测试结果
    """
    logger.info(f"执行测试用例: {case.get('case_name')}")
    
    # 发送登录请求
    response = api_client.post(
        case.get('endpoint', '/admin/admins/login'),
        json={
            "ausername": case.get('ausername'),
            "apassword": case.get('apassword')
        }
    )
    
    # 验证HTTP状态码（通常应该是200，表示请求成功到达服务器）
    assert response.status_code == 200, \
        f"HTTP状态码错误，期望: 200, 实际: {response.status_code}, 响应: {response.text[:200]}"
    
    # 解析响应体
    response_data = response.json()
    logger.info(f"响应数据: {response_data}")
    
    # 获取业务状态码（可能在不同字段中：code、status、result等）
    business_code = (
        response_data.get('code') or 
        response_data.get('status') or 
        response_data.get('result') or
        response_data.get('success')
    )
    
    # 将业务状态码转换为数字（接口可能返回字符串'1'/'0'或数字1/0）
    if business_code is not None:
        try:
            business_code = int(business_code)
        except (ValueError, TypeError):
            # 如果无法转换为数字，尝试转换为布尔值再转数字
            business_code = 1 if business_code else 0
    
    # 验证业务状态码
    expected_code = int(case.get('expected_status', 1))
    assert business_code == expected_code, \
        f"业务状态码不匹配，期望: {expected_code}, 实际: {business_code}, 响应: {response_data}"
    
    # 验证响应内容（成功时验证token）
    if business_code == 1 and case.get('expected_token'):
        # 检查token（可能在data字段中）
        has_token = (
            "token" in response_data or 
            "access_token" in response_data or
            (isinstance(response_data.get("data"), dict) and 
             ("token" in response_data.get("data", {}) or "access_token" in response_data.get("data", {})))
        )
        assert has_token, f"响应中未找到token，响应数据: {response_data}"

