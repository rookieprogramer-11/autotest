@echo off
REM 本代码由Cursor生成
REM 安装项目依赖脚本

echo ========================================
echo 安装项目依赖
echo ========================================
echo.

REM 检查Python是否安装
python --version >nul 2>&1
if errorlevel 1 (
    echo 错误: 未找到Python，请先安装Python 3.8+
    echo 下载地址: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo 检测到Python版本:
python --version
echo.

REM 检查虚拟环境
if not exist "venv\Scripts\activate.bat" (
    echo 正在创建虚拟环境...
    python -m venv venv
    if errorlevel 1 (
        echo 错误: 创建虚拟环境失败
        pause
        exit /b 1
    )
)

REM 激活虚拟环境
echo 激活虚拟环境...
call venv\Scripts\activate.bat

REM 升级pip
echo 升级pip...
python -m pip install --upgrade pip -q

REM 安装依赖
echo.
echo 正在安装项目依赖...
echo.
python -m pip install -r requirements.txt

if errorlevel 1 (
    echo.
    echo 错误: 依赖安装失败
    pause
    exit /b 1
)

echo.
echo ========================================
echo 依赖安装完成！
echo ========================================
echo.
echo 验证安装...
python -c "import yaml; print('✓ yaml模块安装成功')"
python -c "import pytest; print('✓ pytest模块安装成功')"
python -c "import requests; print('✓ requests模块安装成功')"
python -c "import pandas; print('✓ pandas模块安装成功')"
python -c "import loguru; print('✓ loguru模块安装成功')"

echo.
echo 所有依赖已安装完成！
echo.
pause

