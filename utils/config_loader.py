# 本代码由Cursor生成
"""
配置加载工具类
功能：加载和管理测试配置文件
参数：无
返回：配置对象
"""
import os
import yaml
from pathlib import Path
from typing import Dict, Any
from dotenv import load_dotenv

# 加载 .env 文件
load_dotenv()

# 获取项目根目录
BASE_DIR = Path(__file__).parent.parent
CONFIG_DIR = BASE_DIR / "config"


class ConfigLoader:
    """配置加载器类"""
    
    def __init__(self):
        """初始化配置加载器"""
        self.config: Dict[str, Any] = {}
        self._load_config()
    
    def _load_config(self):
        """加载配置文件"""
        config_file = CONFIG_DIR / "config.yaml"
        
        if config_file.exists():
            with open(config_file, 'r', encoding='utf-8') as f:
                self.config = yaml.safe_load(f) or {}
        else:
            self.config = {}
    
    def get(self, key: str, default: Any = None) -> Any:
        """
        获取配置值
        功能：根据键获取配置值，支持点号分隔的嵌套键
        参数：
            key: 配置键，支持点号分隔（如：environments.dev.base_url）
            default: 默认值
        返回：配置值
        """
        keys = key.split('.')
        value = self.config
        
        for k in keys:
            if isinstance(value, dict) and k in value:
                value = value[k]
            else:
                return default
        
        return value
    
    def get_environment(self, env: str = None) -> Dict[str, Any]:
        """
        获取环境配置
        功能：获取指定环境的配置信息
        参数：
            env: 环境名称，如果不指定则从环境变量或默认配置获取
        返回：环境配置字典
        """
        if env is None:
            env = os.getenv('TEST_ENV', self.get('test.default_environment', 'dev'))
        
        env_config = self.get(f'environments.{env}', {})
        return env_config
    
    def get_base_url(self, env: str = None) -> str:
        """
        获取基础URL
        功能：获取指定环境的基础URL
        参数：
            env: 环境名称
        返回：基础URL字符串
        """
        env_config = self.get_environment(env)
        return env_config.get('base_url', '')
    
    def get_database_config(self, env: str = None) -> Dict[str, Any]:
        """
        获取数据库配置
        功能：获取指定环境的数据库配置
        参数：
            env: 环境名称
        返回：数据库配置字典
        """
        env_config = self.get_environment(env)
        return env_config.get('database', {})
    
    def get_api_config(self, env: str = None) -> Dict[str, Any]:
        """
        获取API配置
        功能：获取指定环境的API配置
        参数：
            env: 环境名称
        返回：API配置字典
        """
        env_config = self.get_environment(env)
        return env_config.get('api', {})


# 创建全局配置实例
config = ConfigLoader()

