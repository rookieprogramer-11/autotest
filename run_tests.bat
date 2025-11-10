@echo off
REM 本代码由Cursor生成
REM Windows 测试运行脚本

echo ========================================
echo 企业级自动化测试项目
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
echo 正在安装依赖...
pip install -r requirements.txt

echo.
echo ========================================
echo 开始运行测试...
echo ========================================
echo.

REM 运行测试
pytest %*

echo.
echo ========================================
echo 测试完成！
echo ========================================
echo.
echo 查看报告：
echo - HTML报告: reports\report.html
echo - 覆盖率报告: reports\coverage\index.html
echo.

pause

