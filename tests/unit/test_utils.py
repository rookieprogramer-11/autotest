# 本代码由Cursor生成
"""
单元测试 - 工具类测试
功能：测试工具类的各项功能
参数：无
返回：测试结果
"""
import pytest
from utils.data_generator import DataGenerator
from utils.config_loader import config


class TestDataGenerator:
    """数据生成器测试类"""
    
    @pytest.mark.unit
    def test_random_string(self):
        """测试随机字符串生成"""
        result = DataGenerator.random_string(10)
        assert len(result) == 10
        assert isinstance(result, str)
    
    @pytest.mark.unit
    def test_random_number(self):
        """测试随机数字生成"""
        result = DataGenerator.random_number(1, 100)
        assert 1 <= result <= 100
        assert isinstance(result, int)
    
    @pytest.mark.unit
    def test_random_email(self):
        """测试随机邮箱生成"""
        result = DataGenerator.random_email()
        assert '@' in result
        assert isinstance(result, str)
    
    @pytest.mark.unit
    def test_random_phone(self):
        """测试随机手机号生成"""
        result = DataGenerator.random_phone()
        assert isinstance(result, str)
        assert len(result) > 0
    
    @pytest.mark.unit
    def test_user_data(self):
        """测试用户数据生成"""
        result = DataGenerator.user_data()
        assert 'name' in result
        assert 'email' in result
        assert 'phone' in result
        assert isinstance(result, dict)


class TestConfigLoader:
    """配置加载器测试类"""
    
    @pytest.mark.unit
    def test_get_config(self):
        """测试配置获取"""
        result = config.get('test.default_environment')
        assert result is not None
    
    @pytest.mark.unit
    def test_get_environment(self):
        """测试环境配置获取"""
        result = config.get_environment('dev')
        assert isinstance(result, dict)
    
    @pytest.mark.unit
    def test_get_base_url(self):
        """测试基础URL获取"""
        result = config.get_base_url('dev')
        assert isinstance(result, str)

