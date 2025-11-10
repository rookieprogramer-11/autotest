#!/bin/bash
# 本代码由Cursor生成
# 安装项目依赖脚本

echo "========================================"
echo "安装项目依赖"
echo "========================================"
echo ""

# 检查Python是否安装
if ! command -v python3 &> /dev/null; then
    echo "错误: 未找到Python3，请先安装Python 3.8+"
    exit 1
fi

echo "检测到Python版本:"
python3 --version
echo ""

# 检查虚拟环境
if [ ! -d "venv" ]; then
    echo "正在创建虚拟环境..."
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        echo "错误: 创建虚拟环境失败"
        exit 1
    fi
fi

# 激活虚拟环境
echo "激活虚拟环境..."
source venv/bin/activate

# 升级pip
echo "升级pip..."
python3 -m pip install --upgrade pip -q

# 安装依赖
echo ""
echo "正在安装项目依赖..."
echo ""
python3 -m pip install -r requirements.txt

if [ $? -ne 0 ]; then
    echo ""
    echo "错误: 依赖安装失败"
    exit 1
fi

echo ""
echo "========================================"
echo "依赖安装完成！"
echo "========================================"
echo ""
echo "验证安装..."
python3 -c "import yaml; print('✓ yaml模块安装成功')"
python3 -c "import pytest; print('✓ pytest模块安装成功')"
python3 -c "import requests; print('✓ requests模块安装成功')"
python3 -c "import pandas; print('✓ pandas模块安装成功')"
python3 -c "import loguru; print('✓ loguru模块安装成功')"

echo ""
echo "所有依赖已安装完成！"
echo ""

