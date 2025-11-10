# 本代码由Cursor生成
"""
API测试 - 登录接口测试（数据驱动）
功能：使用YAML文件中的测试数据测试登录接口
参数：无
返回：测试结果
"""
import pytest
from utils.test_data_loader import test_data_loader
from utils.logger import get_logger

logger = get_logger(__name__)


#@pytest.mark.api
class TestLogin:
    """登录接口测试类"""
    
    @pytest.mark.parametrize("login_case", test_data_loader.get_login_data())
    @pytest.mark.smoke
    def test_login(self, api_client, login_case):
        """
        测试登录接口（数据驱动）
        功能：使用YAML文件中的测试数据测试登录接口
        参数：
            api_client: API客户端fixture
            login_case: 登录测试用例数据（从YAML文件加载）
        返回：测试结果
        """
        case_name = login_case.get('case_name', '未知用例')
        username = login_case.get('username')
        password = login_case.get('password')
        expected_status = login_case.get('expected_status', 200)
        expected_message = login_case.get('expected_message', '')
        expected_token = login_case.get('expected_token', False)
        
        logger.info(f"执行测试用例: {case_name}")
        logger.info(f"用户名: {username}, 密码: {'*' * len(password) if password else '空'}")
        
        # 发送登录请求
        # 注意：这里需要根据实际的登录接口调整
        # 示例使用 httpbin.org 作为演示
        try:
            response = api_client.post(
                "/api/login",  # 实际项目中替换为真实的登录接口
                json={
                    "username": username,
                    "password": password
                }
            )
            
            # 验证状态码
            assert response.status_code == expected_status, \
                f"状态码不匹配，期望: {expected_status}, 实际: {response.status_code}"
            
            # 解析响应
            if response.status_code == 200:
                response_data = response.json()
                
                # 验证是否包含token
                if expected_token:
                    assert "token" in response_data or "access_token" in response_data, \
                        "响应中未找到token字段"
                    logger.info("登录成功，已获取token")
                
                # 验证响应消息
                if expected_message:
                    actual_message = response_data.get('message', '')
                    assert expected_message in actual_message or actual_message in expected_message, \
                        f"响应消息不匹配，期望包含: {expected_message}, 实际: {actual_message}"
            else:
                # 错误情况下的验证
                response_data = response.json() if response.content else {}
                if expected_message:
                    actual_message = response_data.get('message', '') or response_data.get('error', '')
                    assert expected_message in actual_message or actual_message in expected_message, \
                        f"错误消息不匹配，期望包含: {expected_message}, 实际: {actual_message}"
            
            logger.info(f"测试用例 {case_name} 执行成功")
            
        except Exception as e:
            logger.error(f"测试用例 {case_name} 执行失败: {str(e)}")
            raise

