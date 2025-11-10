# 本代码由Cursor生成
"""
API客户端工具类
功能：提供统一的HTTP请求封装
参数：无
返回：API客户端实例
"""
import requests
from typing import Dict, Any, Optional
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from utils.config_loader import config
from utils.logger import get_logger

logger = get_logger(__name__)


class APIClient:
    """API客户端类"""
    
    def __init__(self, base_url: str = None, timeout: int = None, retry_times: int = None):
        """
        初始化API客户端
        功能：创建API客户端实例，配置请求参数
        参数：
            base_url: 基础URL，如果不指定则从配置文件获取
            timeout: 超时时间（秒），如果不指定则从配置文件获取
            retry_times: 重试次数，如果不指定则从配置文件获取
        返回：无
        """
        env = config.get_environment()
        self.base_url = base_url or config.get_base_url()
        self.timeout = timeout or env.get('api', {}).get('timeout', 30)
        self.retry_times = retry_times or env.get('api', {}).get('retry_times', 3)
        
        # 创建session
        self.session = requests.Session()
        
        # 配置重试策略
        retry_strategy = Retry(
            total=self.retry_times,
            backoff_factor=1,
            status_forcelist=[500, 502, 503, 504],
            allowed_methods=["HEAD", "GET", "POST", "PUT", "DELETE", "OPTIONS", "TRACE"]
        )
        
        adapter = HTTPAdapter(max_retries=retry_strategy)
        self.session.mount("http://", adapter)
        self.session.mount("https://", adapter)
        
        # 设置默认请求头
        self.session.headers.update({
            'Content-Type': 'application/json',
            'Accept': 'application/json'
        })
    
    def _build_url(self, endpoint: str) -> str:
        """
        构建完整URL
        功能：将端点路径与基础URL组合
        参数：
            endpoint: API端点路径
        返回：完整URL字符串
        """
        if endpoint.startswith('http'):
            return endpoint
        return f"{self.base_url.rstrip('/')}/{endpoint.lstrip('/')}"
    
    def _request(self, method: str, endpoint: str, **kwargs) -> requests.Response:
        """
        发送HTTP请求
        功能：发送HTTP请求并返回响应
        参数：
            method: HTTP方法（GET、POST、PUT、DELETE等）
            endpoint: API端点路径
            **kwargs: 其他请求参数（data、json、headers等）
        返回：响应对象
        """
        url = self._build_url(endpoint)
        logger.info(f"发送 {method} 请求到: {url}")
        
        try:
            response = self.session.request(
                method=method,
                url=url,
                timeout=self.timeout,
                **kwargs
            )
            logger.info(f"响应状态码: {response.status_code}")
            return response
        except requests.exceptions.RequestException as e:
            logger.error(f"请求失败: {str(e)}")
            raise
    
    def get(self, endpoint: str, params: Dict = None, headers: Dict = None) -> requests.Response:
        """
        发送GET请求
        功能：发送GET请求
        参数：
            endpoint: API端点路径
            params: 查询参数
            headers: 请求头
        返回：响应对象
        """
        return self._request('GET', endpoint, params=params, headers=headers)
    
    def post(self, endpoint: str, data: Any = None, json: Any = None, headers: Dict = None) -> requests.Response:
        """
        发送POST请求
        功能：发送POST请求
        参数：
            endpoint: API端点路径
            data: 表单数据
            json: JSON数据
            headers: 请求头
        返回：响应对象
        """
        return self._request('POST', endpoint, data=data, json=json, headers=headers)
    
    def put(self, endpoint: str, data: Any = None, json: Any = None, headers: Dict = None) -> requests.Response:
        """
        发送PUT请求
        功能：发送PUT请求
        参数：
            endpoint: API端点路径
            data: 表单数据
            json: JSON数据
            headers: 请求头
        返回：响应对象
        """
        return self._request('PUT', endpoint, data=data, json=json, headers=headers)
    
    def delete(self, endpoint: str, headers: Dict = None) -> requests.Response:
        """
        发送DELETE请求
        功能：发送DELETE请求
        参数：
            endpoint: API端点路径
            headers: 请求头
        返回：响应对象
        """
        return self._request('DELETE', endpoint, headers=headers)
    
    def set_auth(self, token: str, auth_type: str = 'Bearer'):
        """
        设置认证信息
        功能：设置请求的认证token
        参数：
            token: 认证token
            auth_type: 认证类型，默认为Bearer
        返回：无
        """
        self.session.headers.update({
            'Authorization': f'{auth_type} {token}'
        })
    
    def clear_auth(self):
        """
        清除认证信息
        功能：清除请求的认证信息
        参数：无
        返回：无
        """
        if 'Authorization' in self.session.headers:
            del self.session.headers['Authorization']

