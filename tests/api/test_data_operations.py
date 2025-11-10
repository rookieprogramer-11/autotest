# 本代码由Cursor生成
"""
API测试 - 数据操作测试（包含结果验证）
功能：测试添加、更新、删除接口，并使用API或数据库验证结果
参数：无
返回：测试结果
"""
import pytest
from utils.test_data_loader import test_data_loader
from utils.test_validator import TestValidator
from utils.logger import get_logger

logger = get_logger(__name__)


#@pytest.mark.api
class TestDataOperations:
    """数据操作测试类"""
    
    @pytest.mark.parametrize("add_case", test_data_loader.get_test_cases("api_test_data.yaml", "add_data_cases"))
    @pytest.mark.smoke
    def test_add_data_with_verification(self, api_client, db_client, add_case):
        """
        测试添加数据并验证结果
        功能：调用添加接口，然后通过API或数据库验证数据是否正确添加
        参数：
            api_client: API客户端fixture
            db_client: 数据库客户端fixture
            add_case: 添加数据测试用例（从YAML文件加载）
        返回：测试结果
        """
        case_name = add_case.get('case_name', '未知用例')
        test_data = add_case.get('data', {})
        expected_status = add_case.get('expected_status', 200)
        verify_method = add_case.get('verify_method', 'api')
        verify_endpoint = add_case.get('verify_endpoint', '')
        verify_params = add_case.get('verify_params', {})
        verify_sql = add_case.get('verify_sql', '')
        verify_fields = add_case.get('verify_fields', [])
        
        logger.info(f"执行测试用例: {case_name}")
        logger.info(f"测试数据: {test_data}")
        
        # 步骤1: 调用添加接口
        try:
            response = api_client.post(
                "/api/users",  # 实际项目中替换为真实的添加接口
                json=test_data
            )
            
            # 验证添加接口响应
            assert response.status_code == expected_status, \
                f"添加接口状态码不匹配，期望: {expected_status}, 实际: {response.status_code}"
            
            if response.status_code == 200:
                response_data = response.json()
                logger.info(f"添加接口响应: {response_data}")
                
                # 获取添加后的数据ID（如果有）
                added_id = response_data.get('id') or response_data.get('data', {}).get('id')
                
                # 步骤2: 验证数据是否正确添加
                validator = TestValidator(api_client=api_client, db_client=db_client)
                
                if verify_method == 'api':
                    # 方式1: 通过API查询验证（推荐，更接近用户行为）
                    logger.info(f"使用API方式验证数据，端点: {verify_endpoint}")
                    
                    # 构建查询参数
                    query_params = verify_params.copy()
                    if added_id:
                        query_params['id'] = added_id
                    
                    verify_result = validator.verify_by_api(
                        endpoint=verify_endpoint,
                        method="GET",
                        params=query_params,
                        expected_data=test_data,
                        expected_fields=verify_fields
                    )
                    
                    assert verify_result['success'], \
                        f"API验证失败: {verify_result['message']}"
                    
                    logger.info(f"API验证成功: {verify_result['message']}")
                    logger.info(f"验证到的数据: {verify_result.get('actual_data')}")
                
                elif verify_method == 'database':
                    # 方式2: 通过数据库直接验证（更直接，但需要数据库访问权限）
                    logger.info(f"使用数据库方式验证数据，SQL: {verify_sql}")
                    
                    # 如果SQL中包含占位符，需要替换
                    if verify_sql and '{' in verify_sql:
                        # 使用test_data填充SQL中的占位符
                        sql = verify_sql.format(**test_data)
                    else:
                        sql = verify_sql
                    
                    verify_result = validator.verify_by_database(
                        sql=sql,
                        expected_data=test_data,
                        expected_count=1
                    )
                    
                    assert verify_result['success'], \
                        f"数据库验证失败: {verify_result['message']}"
                    
                    logger.info(f"数据库验证成功: {verify_result['message']}")
                    logger.info(f"验证到的数据: {verify_result.get('actual_data')}")
                
                else:
                    pytest.skip(f"不支持的验证方法: {verify_method}")
            
            logger.info(f"测试用例 {case_name} 执行成功")
            
        except Exception as e:
            logger.error(f"测试用例 {case_name} 执行失败: {str(e)}")
            raise
    
    @pytest.mark.parametrize("update_case", test_data_loader.get_test_cases("api_test_data.yaml", "update_data_cases"))
    def test_update_data_with_verification(self, api_client, db_client, update_case):
        """
        测试更新数据并验证结果
        功能：调用更新接口，然后验证数据是否正确更新
        参数：
            api_client: API客户端fixture
            db_client: 数据库客户端fixture
            update_case: 更新数据测试用例
        返回：测试结果
        """
        case_name = update_case.get('case_name', '未知用例')
        user_id = update_case.get('user_id')
        test_data = update_case.get('data', {})
        verify_method = update_case.get('verify_method', 'api')
        verify_endpoint = update_case.get('verify_endpoint', '')
        
        logger.info(f"执行测试用例: {case_name}")
        
        # 调用更新接口
        response = api_client.put(
            f"/api/users/{user_id}",
            json=test_data
        )
        
        assert response.status_code == 200, f"更新接口失败，状态码: {response.status_code}"
        
        # 验证更新结果
        validator = TestValidator(api_client=api_client, db_client=db_client)
        
        if verify_method == 'api':
            verify_result = validator.verify_by_api(
                endpoint=verify_endpoint,
                expected_data=test_data
            )
            assert verify_result['success'], f"API验证失败: {verify_result['message']}"
        
        logger.info(f"测试用例 {case_name} 执行成功")
    
    @pytest.mark.parametrize("delete_case", test_data_loader.get_test_cases("api_test_data.yaml", "delete_data_cases"))
    def test_delete_data_with_verification(self, api_client, db_client, delete_case):
        """
        测试删除数据并验证结果
        功能：调用删除接口，然后验证数据是否已删除
        参数：
            api_client: API客户端fixture
            db_client: 数据库客户端fixture
            delete_case: 删除数据测试用例
        返回：测试结果
        """
        case_name = delete_case.get('case_name', '未知用例')
        user_id = delete_case.get('user_id')
        verify_method = delete_case.get('verify_method', 'database')
        verify_sql = delete_case.get('verify_sql', '')
        expected_count = delete_case.get('expected_count', 0)
        
        logger.info(f"执行测试用例: {case_name}")
        
        # 调用删除接口
        response = api_client.delete(f"/api/users/{user_id}")
        
        assert response.status_code == 200, f"删除接口失败，状态码: {response.status_code}"
        
        # 验证删除结果
        validator = TestValidator(api_client=api_client, db_client=db_client)
        
        if verify_method == 'database':
            verify_result = validator.verify_by_database(
                sql=verify_sql,
                expected_count=expected_count
            )
            assert verify_result['success'], f"数据库验证失败: {verify_result['message']}"
            logger.info(f"验证成功，数据已删除")
        
        logger.info(f"测试用例 {case_name} 执行成功")

