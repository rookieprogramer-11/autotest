# 本代码由Cursor生成
"""
数据生成工具类
功能：提供测试数据生成功能
参数：无
返回：生成的数据
"""
from faker import Faker
from typing import Dict, Any
import random
import string

# 初始化Faker，支持中文
fake = Faker('zh_CN')


class DataGenerator:
    """数据生成器类"""
    
    @staticmethod
    def random_string(length: int = 10) -> str:
        """
        生成随机字符串
        功能：生成指定长度的随机字符串
        参数：
            length: 字符串长度
        返回：随机字符串
        """
        return ''.join(random.choices(string.ascii_letters + string.digits, k=length))
    
    @staticmethod
    def random_number(min_value: int = 0, max_value: int = 100) -> int:
        """
        生成随机数字
        功能：生成指定范围内的随机整数
        参数：
            min_value: 最小值
            max_value: 最大值
        返回：随机整数
        """
        return random.randint(min_value, max_value)
    
    @staticmethod
    def random_email() -> str:
        """
        生成随机邮箱
        功能：生成随机邮箱地址
        参数：无
        返回：邮箱字符串
        """
        return fake.email()
    
    @staticmethod
    def random_phone() -> str:
        """
        生成随机手机号
        功能：生成随机手机号码
        参数：无
        返回：手机号字符串
        """
        return fake.phone_number()
    
    @staticmethod
    def random_name() -> str:
        """
        生成随机姓名
        功能：生成随机中文姓名
        参数：无
        返回：姓名字符串
        """
        return fake.name()
    
    @staticmethod
    def random_address() -> str:
        """
        生成随机地址
        功能：生成随机中文地址
        参数：无
        返回：地址字符串
        """
        return fake.address()
    
    @staticmethod
    def random_company() -> str:
        """
        生成随机公司名
        功能：生成随机公司名称
        参数：无
        返回：公司名字符串
        """
        return fake.company()
    
    @staticmethod
    def random_date(start_date: str = '-30d', end_date: str = 'today') -> str:
        """
        生成随机日期
        功能：生成指定范围内的随机日期
        参数：
            start_date: 开始日期（相对日期，如'-30d'）
            end_date: 结束日期（相对日期，如'today'）
        返回：日期字符串（YYYY-MM-DD）
        """
        return fake.date_between(start_date=start_date, end_date=end_date).strftime('%Y-%m-%d')
    
    @staticmethod
    def random_datetime(start_date: str = '-30d', end_date: str = 'today') -> str:
        """
        生成随机日期时间
        功能：生成指定范围内的随机日期时间
        参数：
            start_date: 开始日期（相对日期）
            end_date: 结束日期（相对日期）
        返回：日期时间字符串（YYYY-MM-DD HH:MM:SS）
        """
        return fake.date_time_between(start_date=start_date, end_date=end_date).strftime('%Y-%m-%d %H:%M:%S')
    
    @staticmethod
    def user_data() -> Dict[str, Any]:
        """
        生成用户数据
        功能：生成完整的用户测试数据
        参数：无
        返回：用户数据字典
        """
        return {
            'name': DataGenerator.random_name(),
            'email': DataGenerator.random_email(),
            'phone': DataGenerator.random_phone(),
            'address': DataGenerator.random_address(),
            'company': DataGenerator.random_company()
        }

