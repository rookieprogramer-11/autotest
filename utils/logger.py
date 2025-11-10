# 本代码由Cursor生成
"""
日志工具类
功能：提供统一的日志记录功能
参数：无
返回：logger 实例
"""
import os
import sys
from pathlib import Path
from loguru import logger

# 获取项目根目录
BASE_DIR = Path(__file__).parent.parent

# 创建日志目录
LOG_DIR = BASE_DIR / "logs"
LOG_DIR.mkdir(exist_ok=True)

# 移除默认的 logger
logger.remove()

# 添加控制台输出
logger.add(
    sys.stdout,
    format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - <level>{message}</level>",
    level="INFO",
    colorize=True
)

# 添加文件输出
logger.add(
    LOG_DIR / "test_{time:YYYY-MM-DD}.log",
    format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}",
    level="DEBUG",
    rotation="00:00",
    retention="30 days",
    compression="zip",
    encoding="utf-8"
)

# 添加错误日志文件
logger.add(
    LOG_DIR / "error_{time:YYYY-MM-DD}.log",
    format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}",
    level="ERROR",
    rotation="00:00",
    retention="30 days",
    compression="zip",
    encoding="utf-8"
)

def get_logger(name: str = None):
    """
    获取 logger 实例
    功能：返回配置好的 logger 实例
    参数：
        name: logger 名称，默认为 None
    返回：logger 实例
    """
    if name:
        return logger.bind(name=name)
    return logger

