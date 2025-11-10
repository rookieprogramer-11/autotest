# 本代码由Cursor生成
"""
pytest 配置文件
功能：定义全局 fixtures 和测试配置
参数：无
返回：fixture 对象
"""
import pytest
import os
from pathlib import Path
from utils.api_client import APIClient
from utils.database import Database
from utils.config_loader import config
from utils.logger import get_logger
from utils.test_data_loader import TestDataLoader
from utils.test_validator import TestValidator

logger = get_logger(__name__)


@pytest.fixture(scope="session")
def test_env():
    """
    获取测试环境
    功能：从环境变量或配置文件获取测试环境
    参数：无
    返回：环境名称字符串
    """
    env = os.getenv('TEST_ENV', config.get('test.default_environment', 'dev'))
    logger.info(f"当前测试环境: {env}")
    return env


@pytest.fixture(scope="session")
def api_client(test_env):
    """
    API客户端 fixture
    功能：创建API客户端实例
    参数：
        test_env: 测试环境名称
    返回：APIClient 实例
    """
    client = APIClient()
    logger.info(f"API客户端已创建，基础URL: {client.base_url}")
    yield client
    logger.info("API客户端已关闭")


@pytest.fixture(scope="session")
def db_client(test_env):
    """
    数据库客户端 fixture
    功能：创建数据库客户端实例
    参数：
        test_env: 测试环境名称
    返回：Database 实例
    """
    db = Database(env=test_env)
    logger.info(f"数据库客户端已创建")
    yield db
    logger.info("数据库客户端已关闭")


@pytest.fixture(scope="function")
def clean_test_data(db_client):
    """
    清理测试数据 fixture
    功能：测试前后清理测试数据
    参数：
        db_client: 数据库客户端
    返回：无
    """
    # 测试前清理（如果需要）
    yield
    # 测试后清理（如果需要）
    logger.info("测试数据清理完成")


@pytest.fixture(autouse=True)
def setup_test(request):
    """
    测试设置 fixture
    功能：每个测试用例执行前后的设置和清理
    参数：
        request: pytest request 对象
    返回：无
    """
    # 测试开始
    test_name = request.node.name
    logger.info(f"开始执行测试: {test_name}")
    
    yield
    
    # 测试结束
    logger.info(f"测试执行完成: {test_name}")


@pytest.fixture
def temp_dir():
    """
    临时目录 fixture
    功能：创建临时目录用于测试
    参数：无
    返回：临时目录路径
    """
    temp_path = Path("temp")
    temp_path.mkdir(exist_ok=True)
    yield temp_path
    # 清理临时文件
    import shutil
    if temp_path.exists():
        shutil.rmtree(temp_path)


@pytest.fixture(scope="session")
def test_data_loader():
    """
    测试数据加载器 fixture
    功能：创建测试数据加载器实例
    参数：无
    返回：TestDataLoader 实例
    """
    loader = TestDataLoader()
    logger.info("测试数据加载器已创建")
    return loader


@pytest.fixture
def test_validator(api_client, db_client):
    """
    测试验证器 fixture
    功能：创建测试结果验证器实例
    参数：
        api_client: API客户端
        db_client: 数据库客户端
    返回：TestValidator 实例
    """
    validator = TestValidator(api_client=api_client, db_client=db_client)
    logger.info("测试验证器已创建")
    return validator


@pytest.fixture
def login_test_data(test_data_loader):
    """
    登录测试数据 fixture
    功能：加载登录测试数据
    参数：
        test_data_loader: 测试数据加载器
    返回：登录测试数据列表
    """
    data = test_data_loader.get_login_data()
    logger.info(f"加载登录测试数据，共 {len(data)} 条")
    return data

