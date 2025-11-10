# 本代码由Cursor生成
"""
测试结果验证工具类
功能：提供API和数据库两种方式验证测试结果
参数：无
返回：验证结果
"""
from typing import Dict, Any, List, Optional
from utils.api_client import APIClient
from utils.database import Database
from utils.logger import get_logger

logger = get_logger(__name__)


class TestValidator:
    """测试结果验证器类"""
    
    def __init__(self, api_client: APIClient = None, db_client: Database = None):
        """
        初始化测试验证器
        功能：创建测试验证器实例
        参数：
            api_client: API客户端实例（可选）
            db_client: 数据库客户端实例（可选）
        返回：无
        """
        self.api_client = api_client
        self.db_client = db_client
    
    def verify_by_api(self, endpoint: str, method: str = "GET", 
                     params: Dict = None, expected_data: Dict = None,
                     expected_fields: List[str] = None) -> Dict[str, Any]:
        """
        通过API验证数据
        功能：调用查询接口验证数据是否存在和正确
        参数：
            endpoint: API端点路径
            method: HTTP方法，默认为GET
            params: 查询参数（用于过滤数据）
            expected_data: 期望的数据内容（字典）
            expected_fields: 期望存在的字段列表
        返回：验证结果字典，包含success、message、actual_data等
        """
        if not self.api_client:
            raise ValueError("API客户端未初始化，无法进行API验证")
        
        try:
            # 发送请求
            if method.upper() == "GET":
                response = self.api_client.get(endpoint, params=params)
            elif method.upper() == "POST":
                response = self.api_client.post(endpoint, json=params)
            else:
                raise ValueError(f"不支持的HTTP方法: {method}")
            
            # 检查响应状态
            if response.status_code != 200:
                return {
                    'success': False,
                    'message': f'API请求失败，状态码: {response.status_code}',
                    'status_code': response.status_code
                }
            
            # 解析响应数据
            try:
                actual_data = response.json()
            except:
                actual_data = response.text
            
            # 验证数据
            result = {
                'success': True,
                'message': 'API验证成功',
                'actual_data': actual_data,
                'status_code': response.status_code
            }
            
            # 如果提供了期望数据，进行详细验证
            if expected_data:
                if isinstance(actual_data, dict):
                    # 验证字段值
                    for key, value in expected_data.items():
                        if key not in actual_data:
                            result['success'] = False
                            result['message'] = f'缺少字段: {key}'
                            break
                        elif actual_data[key] != value:
                            result['success'] = False
                            result['message'] = f'字段 {key} 值不匹配，期望: {value}, 实际: {actual_data[key]}'
                            break
                elif isinstance(actual_data, list):
                    # 如果是列表，检查是否包含期望的数据
                    found = False
                    for item in actual_data:
                        if isinstance(item, dict) and all(item.get(k) == v for k, v in expected_data.items()):
                            found = True
                            break
                    if not found:
                        result['success'] = False
                        result['message'] = '列表中未找到期望的数据'
            
            # 验证字段存在性
            if expected_fields and isinstance(actual_data, dict):
                missing_fields = [field for field in expected_fields if field not in actual_data]
                if missing_fields:
                    result['success'] = False
                    result['message'] = f'缺少必需字段: {missing_fields}'
            
            logger.info(f"API验证结果: {result['message']}")
            return result
            
        except Exception as e:
            logger.error(f"API验证异常: {str(e)}")
            return {
                'success': False,
                'message': f'API验证异常: {str(e)}',
                'error': str(e)
            }
    
    def verify_by_database(self, sql: str, expected_data: Dict = None,
                          expected_count: int = None) -> Dict[str, Any]:
        """
        通过数据库验证数据
        功能：直接查询数据库验证数据是否存在和正确
        参数：
            sql: SQL查询语句
            expected_data: 期望的数据内容（字典）
            expected_count: 期望的记录数
        返回：验证结果字典，包含success、message、actual_data等
        """
        if not self.db_client:
            raise ValueError("数据库客户端未初始化，无法进行数据库验证")
        
        try:
            # 执行查询
            result_list = self.db_client.execute_query(sql)
            
            # 验证结果
            result = {
                'success': True,
                'message': '数据库验证成功',
                'actual_data': result_list,
                'count': len(result_list)
            }
            
            # 验证记录数
            if expected_count is not None:
                if len(result_list) != expected_count:
                    result['success'] = False
                    result['message'] = f'记录数不匹配，期望: {expected_count}, 实际: {len(result_list)}'
                    return result
            
            # 验证数据内容
            if expected_data and result_list:
                # 检查第一条记录是否匹配
                first_record = result_list[0]
                for key, value in expected_data.items():
                    if key not in first_record:
                        result['success'] = False
                        result['message'] = f'缺少字段: {key}'
                        break
                    elif first_record[key] != value:
                        result['success'] = False
                        result['message'] = f'字段 {key} 值不匹配，期望: {value}, 实际: {first_record[key]}'
                        break
            elif expected_data and not result_list:
                result['success'] = False
                result['message'] = '未查询到数据，但期望有数据'
            
            logger.info(f"数据库验证结果: {result['message']}")
            return result
            
        except Exception as e:
            logger.error(f"数据库验证异常: {str(e)}")
            return {
                'success': False,
                'message': f'数据库验证异常: {str(e)}',
                'error': str(e)
            }
    
    def verify_data_exists(self, data: Dict[str, Any], 
                          verify_method: str = "api",
                          **kwargs) -> Dict[str, Any]:
        """
        验证数据是否存在（统一接口）
        功能：根据指定的验证方法验证数据是否存在
        参数：
            data: 要验证的数据字典
            verify_method: 验证方法，'api' 或 'database'
            **kwargs: 其他参数，根据验证方法不同而不同
                - API验证: endpoint, method, params
                - 数据库验证: sql
        返回：验证结果字典
        """
        if verify_method.lower() == "api":
            endpoint = kwargs.get('endpoint')
            method = kwargs.get('method', 'GET')
            params = kwargs.get('params', {})
            # 将data合并到params中
            if method.upper() == "GET":
                params.update(data)
            return self.verify_by_api(endpoint, method, params, expected_data=data)
        
        elif verify_method.lower() == "database":
            sql = kwargs.get('sql')
            if not sql:
                raise ValueError("数据库验证需要提供SQL语句")
            return self.verify_by_database(sql, expected_data=data)
        
        else:
            raise ValueError(f"不支持的验证方法: {verify_method}")

