@echo off
REM 本代码由Cursor生成
REM 运行管理端登录测试脚本

echo ========================================
echo 管理端登录接口测试
echo ========================================
echo.

REM 检查虚拟环境
if not exist "venv\Scripts\activate.bat" (
    echo 正在创建虚拟环境...
    python -m venv venv
)

REM 激活虚拟环境
call venv\Scripts\activate.bat

REM 安装依赖
echo 正在检查依赖...
pip install -r requirements.txt -q

echo.
echo ========================================
echo 开始运行管理端登录测试...
echo ========================================
echo.

REM 运行管理端登录测试
pytest tests/api/test_admin_login.py -v -s

echo.
echo ========================================
echo 测试完成！
echo ========================================
echo.
echo 查看报告：
echo - HTML报告: reports\report.html
echo.

pause

