# 本代码由Cursor生成
"""
数据库工具类
功能：提供数据库连接和操作功能
参数：无
返回：数据库连接对象
"""
import pymysql
from typing import Dict, List, Any, Optional
from contextlib import contextmanager
from utils.config_loader import config
from utils.logger import get_logger

logger = get_logger(__name__)


class Database:
    """数据库操作类"""
    
    def __init__(self, env: str = None):
        """
        初始化数据库连接
        功能：创建数据库连接配置
        参数：
            env: 环境名称，如果不指定则从配置文件获取
        返回：无
        """
        db_config = config.get_database_config(env)
        self.host = db_config.get('host', 'localhost')
        self.port = db_config.get('port', 3306)
        self.user = db_config.get('user', 'root')
        self.password = db_config.get('password', '')
        self.database = db_config.get('database', '')
        self.charset = db_config.get('charset', 'utf8mb4')
    
    @contextmanager
    def get_connection(self):
        """
        获取数据库连接（上下文管理器）
        功能：提供数据库连接的上下文管理，自动关闭连接
        参数：无
        返回：数据库连接对象
        """
        connection = None
        try:
            connection = pymysql.connect(
                host=self.host,
                port=self.port,
                user=self.user,
                password=self.password,
                database=self.database,
                charset=self.charset,
                cursorclass=pymysql.cursors.DictCursor
            )
            logger.info(f"数据库连接成功: {self.host}:{self.port}/{self.database}")
            yield connection
        except Exception as e:
            logger.error(f"数据库连接失败: {str(e)}")
            raise
        finally:
            if connection:
                connection.close()
                logger.info("数据库连接已关闭")
    
    def execute_query(self, sql: str, params: tuple = None) -> List[Dict[str, Any]]:
        """
        执行查询SQL
        功能：执行SELECT查询并返回结果
        参数：
            sql: SQL查询语句
            params: SQL参数（元组）
        返回：查询结果列表
        """
        with self.get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute(sql, params)
                result = cursor.fetchall()
                logger.info(f"查询执行成功，返回 {len(result)} 条记录")
                return result
    
    def execute_update(self, sql: str, params: tuple = None) -> int:
        """
        执行更新SQL
        功能：执行INSERT、UPDATE、DELETE语句并返回影响行数
        参数：
            sql: SQL更新语句
            params: SQL参数（元组）
        返回：影响的行数
        """
        with self.get_connection() as conn:
            with conn.cursor() as cursor:
                affected_rows = cursor.execute(sql, params)
                conn.commit()
                logger.info(f"更新执行成功，影响 {affected_rows} 行")
                return affected_rows
    
    def execute_many(self, sql: str, params_list: List[tuple]) -> int:
        """
        批量执行SQL
        功能：批量执行SQL语句
        参数：
            sql: SQL语句
            params_list: 参数列表
        返回：影响的行数
        """
        with self.get_connection() as conn:
            with conn.cursor() as cursor:
                affected_rows = cursor.executemany(sql, params_list)
                conn.commit()
                logger.info(f"批量执行成功，影响 {affected_rows} 行")
                return affected_rows

