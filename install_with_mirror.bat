@echo off
REM 本代码由Cursor生成
REM 使用国内镜像源安装依赖（解决网络问题）

echo ========================================
echo 使用国内镜像源安装项目依赖
echo ========================================
echo.

REM 检查Python
python --version >nul 2>&1
if errorlevel 1 (
    echo 错误: 未找到Python
    pause
    exit /b 1
)

REM 激活虚拟环境（如果存在）
if exist "venv\Scripts\activate.bat" (
    call venv\Scripts\activate.bat
)

echo 正在使用清华镜像源安装依赖...
echo.

REM 使用清华镜像源安装
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple

if errorlevel 1 (
    echo.
    echo 尝试使用阿里云镜像源...
    pip install -r requirements.txt -i https://mirrors.aliyun.com/pypi/simple/
)

echo.
echo ========================================
echo 安装完成！
echo ========================================
echo.
echo 验证安装...
python -c "import yaml; print('✓ yaml')" 2>nul || echo "✗ yaml"
python -c "import pymysql; print('✓ pymysql')" 2>nul || echo "✗ pymysql"
python -c "import pytest; print('✓ pytest')" 2>nul || echo "✗ pytest"
python -c "import requests; print('✓ requests')" 2>nul || echo "✗ requests"
python -c "from dotenv import load_dotenv; print('✓ python-dotenv')" 2>nul || echo "✗ python-dotenv"

echo.
pause

