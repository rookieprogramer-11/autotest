# 本代码由Cursor生成
"""
测试数据加载工具类
功能：从YAML和Excel文件中加载测试数据，支持数据驱动测试
参数：无
返回：测试数据
"""
import yaml
import pandas as pd
from pathlib import Path
from typing import List, Dict, Any, Union
from utils.logger import get_logger

logger = get_logger(__name__)

# 获取项目根目录
BASE_DIR = Path(__file__).parent.parent
TEST_DATA_DIR = BASE_DIR / "test_data"


class TestDataLoader:
    """测试数据加载器类"""
    
    def __init__(self, data_dir: Path = None):
        """
        初始化测试数据加载器
        功能：创建测试数据加载器实例
        参数：
            data_dir: 测试数据目录路径，默认为 test_data 目录
        返回：无
        """
        self.data_dir = data_dir or TEST_DATA_DIR
        self.data_dir.mkdir(exist_ok=True)
    
    def load_yaml(self, file_name: str) -> Union[Dict, List]:
        """
        从YAML文件加载数据
        功能：读取YAML格式的测试数据文件
        参数：
            file_name: YAML文件名（包含.yaml扩展名）
        返回：YAML数据（字典或列表）
        """
        file_path = self.data_dir / file_name
        if not file_path.exists():
            logger.warning(f"YAML文件不存在: {file_path}")
            return {}
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = yaml.safe_load(f)
                logger.info(f"成功加载YAML文件: {file_name}, 数据条数: {len(data) if isinstance(data, list) else 'N/A'}")
                return data or {}
        except Exception as e:
            logger.error(f"加载YAML文件失败: {file_name}, 错误: {str(e)}")
            raise
    
    def load_excel(self, file_name: str, sheet_name: str = None) -> List[Dict[str, Any]]:
        """
        从Excel文件加载数据
        功能：读取Excel格式的测试数据文件，返回字典列表
        参数：
            file_name: Excel文件名（包含.xlsx扩展名）
            sheet_name: 工作表名称，如果不指定则读取第一个工作表
        返回：字典列表，每个字典代表一行数据
        """
        file_path = self.data_dir / file_name
        if not file_path.exists():
            logger.warning(f"Excel文件不存在: {file_path}")
            return []
        
        try:
            # 读取Excel文件
            if sheet_name:
                df = pd.read_excel(file_path, sheet_name=sheet_name)
            else:
                df = pd.read_excel(file_path)
            
            # 将DataFrame转换为字典列表
            # 处理NaN值，转换为None
            data = df.where(pd.notnull(df), None).to_dict('records')
            logger.info(f"成功加载Excel文件: {file_name}, 工作表: {sheet_name or '默认'}, 数据条数: {len(data)}")
            return data
        except Exception as e:
            logger.error(f"加载Excel文件失败: {file_name}, 错误: {str(e)}")
            raise
    
    def get_test_cases(self, file_name: str, case_key: str = None) -> List[Dict[str, Any]]:
        """
        获取测试用例
        功能：从YAML或Excel文件中获取测试用例数据
        参数：
            file_name: 数据文件名
            case_key: 如果是YAML文件，指定用例数据的键名（可选）
        返回：测试用例列表
        """
        file_path = Path(file_name)
        
        # 判断文件类型
        if file_path.suffix.lower() in ['.yaml', '.yml']:
            data = self.load_yaml(file_name)
            if case_key:
                # 如果指定了键名，从字典中获取
                if isinstance(data, dict) and case_key in data:
                    cases = data[case_key]
                    if isinstance(cases, list):
                        return cases
                    else:
                        return [cases]
            elif isinstance(data, list):
                return data
            elif isinstance(data, dict):
                # 如果是字典，尝试获取常见的键名
                for key in ['test_cases', 'cases', 'data']:
                    if key in data and isinstance(data[key], list):
                        return data[key]
                # 如果没有找到，返回整个字典作为单个用例
                return [data]
            return []
        
        elif file_path.suffix.lower() in ['.xlsx', '.xls']:
            return self.load_excel(file_name)
        
        else:
            logger.error(f"不支持的文件格式: {file_name}")
            return []
    
    def get_login_data(self, file_name: str = "login_data.yaml") -> List[Dict[str, Any]]:
        """
        获取登录测试数据
        功能：专门用于获取登录接口的测试数据
        参数：
            file_name: 数据文件名，默认为 login_data.yaml
        返回：登录测试数据列表
        """
        return self.get_test_cases(file_name, case_key='login_cases')


# 创建全局数据加载器实例
test_data_loader = TestDataLoader()

