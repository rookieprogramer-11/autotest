# 本代码由Cursor生成
"""
API测试 - 基础API测试
功能：测试API的基本功能
参数：无
返回：测试结果
"""
import pytest
import requests
from utils.api_client import APIClient


#@pytest.mark.api
class TestAPIBasic:
    """API基础测试类"""
    
    @pytest.mark.smoke
    def test_api_client_init(self, api_client):
        """测试API客户端初始化"""
        assert api_client is not None
        assert api_client.base_url is not None
    
    @pytest.mark.smoke
    def test_get_request(self, api_client):
        """测试GET请求"""
        # 注意：这里使用一个公开的测试API
        # 实际项目中应该替换为实际的API端点
        try:
            # 使用 httpbin.org 作为测试API
            response = api_client.get("https://httpbin.org/get")
            assert response.status_code == 200
            assert response.json() is not None
        except requests.exceptions.RequestException:
            pytest.skip("网络连接失败，跳过此测试")
    
    @pytest.mark.smoke
    def test_post_request(self, api_client):
        """测试POST请求"""
        try:
            test_data = {"key": "value", "test": "data"}
            response = api_client.post("https://httpbin.org/post", json=test_data)
            assert response.status_code == 200
            json_response = response.json()
            assert json_response.get('json') == test_data
        except requests.exceptions.RequestException:
            pytest.skip("网络连接失败，跳过此测试")
    
    @pytest.mark.smoke
    def test_put_request(self, api_client):
        """测试PUT请求"""
        try:
            test_data = {"key": "updated_value"}
            response = api_client.put("https://httpbin.org/put", json=test_data)
            assert response.status_code == 200
        except requests.exceptions.RequestException:
            pytest.skip("网络连接失败，跳过此测试")
    
    @pytest.mark.smoke
    def test_delete_request(self, api_client):
        """测试DELETE请求"""
        try:
            response = api_client.delete("https://httpbin.org/delete")
            assert response.status_code == 200
        except requests.exceptions.RequestException:
            pytest.skip("网络连接失败，跳过此测试")
    
    @pytest.mark.smoke
    def test_auth_header(self, api_client):
        """测试认证头设置"""
        token = "test_token_12345"
        api_client.set_auth(token)
        assert 'Authorization' in api_client.session.headers
        assert api_client.session.headers['Authorization'] == f'Bearer {token}'
        
        api_client.clear_auth()
        assert 'Authorization' not in api_client.session.headers

