# 问题排查指南

## 问题 1：TypeError: expected str, bytes or os.PathLike object, not NoneType

### 错误信息

```
File "C:\Users\...\pytest_django_dotenv\plugin.py", line 17, in pytest_load_initial_conftests
    dotenv.read_dotenv(os.path.join(virtual_env_path, f'../{early_config.getini("env_path")[0]}'))
TypeError: expected str, bytes or os.PathLike object, not NoneType
```

### 原因

系统中安装了 `pytest-django-dotenv` 插件，但项目不是 Django 项目，且配置中缺少 `env_path`。

### 解决方案

**方案 1：禁用插件（推荐）**

已在 `pytest.ini` 中添加了 `-p no:django-dotenv` 来禁用该插件。

如果问题仍然存在，可以手动在 `pytest.ini` 的 `addopts` 中添加：

```ini
-p no:django-dotenv
```

**方案 2：卸载插件**

如果不需要该插件，可以卸载：

```bash
pip uninstall pytest-django-dotenv
```

**方案 3：创建 .env 文件**

如果确实需要该插件，创建 `.env` 文件（可以是空文件）：

```bash
# Windows
echo. > .env

# Linux/Mac
touch .env
```

## 问题 2：ImportError: cannot import name 'load_dotenv' from 'dotenv'

### 错误信息

```
ImportError: cannot import name 'load_dotenv' from 'dotenv'
(C:\Users\...\dotenv.py)
```

### 原因

安装了错误的 `dotenv` 包。项目中需要的是 `python-dotenv`，但可能安装了 `django-dotenv` 或其他错误的包。

### 解决方案

**步骤 1：卸载错误的包**

```bash
pip uninstall django-dotenv dotenv -y
```

**步骤 2：安装正确的包**

```bash
pip install python-dotenv
```

**步骤 3：验证安装**

```bash
python -c "from dotenv import load_dotenv; print('python-dotenv安装成功')"
```

如果输出 `python-dotenv安装成功`，说明安装正确。

### 快速修复命令

```bash
# 一键修复
pip uninstall django-dotenv dotenv -y && pip install python-dotenv
```

### 说明

- ✅ **python-dotenv**：正确的包，提供 `load_dotenv()` 函数
- ❌ **django-dotenv**：Django 专用包，不提供 `load_dotenv()`
- ❌ **dotenv**：错误的包名，可能与其他包冲突

## 问题 3：ModuleNotFoundError: No module named 'pymysql'

### 错误信息

```
ModuleNotFoundError: No module named 'pymysql'
```

### 原因

缺少 `pymysql` 模块，这是数据库测试功能所需的依赖。

### 解决方案

**方案 1：使用国内镜像源安装（推荐，速度快）**

```bash
# 使用清华镜像源
pip install pymysql -i https://pypi.tuna.tsinghua.edu.cn/simple

# 或使用阿里云镜像源
pip install pymysql -i https://mirrors.aliyun.com/pypi/simple/
```

**方案 2：直接安装**

```bash
pip install pymysql
```

**方案 3：安装所有依赖**

```bash
# 使用国内镜像源安装所有依赖
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### 验证安装

```bash
python -c "import pymysql; print('pymysql安装成功')"
```

### 说明

- **pymysql**：MySQL 数据库连接库，用于数据库测试功能
- 如果不需要数据库测试功能，可以跳过安装，但需要确保不导入相关模块

## 问题 4：pytest: error: unrecognized arguments

### 错误信息

```
pytest: error: unrecognized arguments: --cov=. --cov-report=html:reports/coverage --alluredir=reports/allure-results
```

### 原因

`pytest.ini` 中配置了需要额外插件的参数，但相应的插件未安装：

- `--cov` 需要 `pytest-cov` 插件
- `--alluredir` 需要 `allure-pytest` 插件
- `--html` 需要 `pytest-html` 插件

### 解决方案

**方案 1：安装缺失的插件（推荐）**

```bash
# 使用国内镜像源安装
pip install pytest-cov allure-pytest pytest-html -i https://pypi.tuna.tsinghua.edu.cn/simple
```

**方案 2：安装所有依赖**

```bash
# 使用国内镜像源安装所有依赖
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

**方案 3：如果不需要这些功能，可以注释掉 pytest.ini 中的相关配置**

编辑 `pytest.ini`，注释掉不需要的选项：

```ini
addopts =
    -v
    # --cov=.
    # --cov-report=html:reports/coverage
    # --alluredir=reports/allure-results
```

### 验证安装

```bash
# 验证插件是否安装
pytest --version
pytest --collect-only  # 应该不会报错
```

### 说明

- **pytest-cov**：代码覆盖率插件
- **allure-pytest**：Allure 报告插件
- **pytest-html**：HTML 报告插件

## 问题 5：ERROR: Unknown config option: reruns

### 错误信息

```
ERROR: Unknown config option: reruns
```

### 原因

`pytest.ini` 中配置了 `reruns` 和 `reruns_delay`，但缺少 `pytest-rerunfailures` 插件。

### 解决方案

**安装 pytest-rerunfailures 插件：**

```bash
# 使用国内镜像源安装
pip install pytest-rerunfailures -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### 说明

- **pytest-rerunfailures**：失败重试插件，允许测试失败后自动重试
- 配置说明：
  - `reruns = 2`：失败后重试 2 次
  - `reruns_delay = 1`：每次重试间隔 1 秒

## 问题 6：ERROR: Unknown config option: timeout

### 错误信息

```
ERROR: Unknown config option: timeout
```

### 原因

`pytest.ini` 中配置了 `timeout` 和 `timeout_method`，但缺少 `pytest-timeout` 插件。

### 解决方案

**安装 pytest-timeout 插件：**

```bash
# 使用国内镜像源安装
pip install pytest-timeout -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### 说明

- **pytest-timeout**：超时控制插件，可以设置测试用例的最大执行时间
- 配置说明：
  - `timeout = 300`：测试用例最大执行时间为 300 秒（5 分钟）
  - `timeout_method = thread`：使用线程方式实现超时控制

## 问题 7：ERROR: file or directory not found:

### 错误信息

```
ERROR: file or directory not found: #
```

### 原因

在 `pytest.ini` 的 `addopts` 选项中使用了行内注释（`#`），pytest 会将 `#` 后面的内容当作文件路径来解析。

### 解决方案

**将行内注释移到单独的行：**

**错误写法：**

```ini
addopts =
    -p no:django-dotenv  # 禁用插件
```

**正确写法：**

```ini
addopts =
    # 禁用插件
    -p no:django-dotenv
```

### 说明

在 `pytest.ini` 的 `addopts` 中不支持行内注释，注释必须单独成行。

## 问题 8：ModuleNotFoundError: No module named 'faker'

### 错误信息

```
ModuleNotFoundError: No module named 'faker'
```

### 原因

缺少 `faker` 模块，这是测试数据生成功能所需的依赖。

### 解决方案

```bash
# 使用国内镜像源安装
pip install faker -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### 说明

- **faker**：测试数据生成库，用于生成随机测试数据

## 问题 9：ModuleNotFoundError: No module named 'yaml'

### 错误信息

```
ImportError while loading conftest 'F:\testx\eneterprise\tests\conftest.py'.
tests\conftest.py:11: in <module>
    from utils.api_client import APIClient
utils\api_client.py:12: in <module>
    from utils.config_loader import config
utils\config_loader.py:9: in <module>
    import yaml
E   ModuleNotFoundError: No module named 'yaml'
```

### 原因

缺少 `pyyaml` 模块，这是读取 YAML 配置文件必需的依赖。

### 解决方案

#### 方案 1：使用安装脚本（推荐）

**Windows:**

```bash
install_dependencies.bat
```

**Linux/Mac:**

```bash
chmod +x install_dependencies.sh
./install_dependencies.sh
```

#### 方案 2：手动安装

**步骤 1：激活虚拟环境**

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

**步骤 2：安装依赖**

```bash
# 安装所有依赖（推荐）
pip install -r requirements.txt

# 或者只安装pyyaml
pip install pyyaml
```

#### 方案 3：如果虚拟环境不存在

**步骤 1：创建虚拟环境**

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

Linux/Mac:

```bash
python3 -m venv venv
source venv/bin/activate
```

**步骤 2：安装依赖**

```bash
pip install -r requirements.txt
```

### 验证安装

安装完成后，验证是否成功：

```bash
python -c "import yaml; print('yaml模块安装成功')"
```

如果输出 `yaml模块安装成功`，说明安装成功。

### 常见问题

#### Q1: 提示 "python 不是内部或外部命令"

**解决：**

1. 确认已安装 Python
2. 将 Python 添加到系统 PATH
3. 或使用完整路径：`C:\Python3x\python.exe -m pip install pyyaml`

#### Q2: 提示 "pip 不是内部或外部命令"

**解决：**

1. 使用 `python -m pip` 代替 `pip`
2. 或重新安装 Python，确保勾选"Add Python to PATH"

#### Q3: 安装速度慢或超时

**解决：**

1. 使用国内镜像源：
   ```bash
   pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
   ```
2. 或使用阿里云镜像：
   ```bash
   pip install -r requirements.txt -i https://mirrors.aliyun.com/pypi/simple/
   ```

#### Q4: 权限错误

**解决：**

1. Windows: 以管理员身份运行命令提示符
2. Linux/Mac: 使用 `sudo`（不推荐）或使用虚拟环境

### 完整依赖列表

项目需要以下主要依赖：

- **pytest** - 测试框架
- **pyyaml** - YAML 文件解析（**当前缺失的模块**）
- **requests** - HTTP 请求
- **pandas** - 数据处理（Excel 支持）
- **openpyxl** - Excel 文件读取
- **loguru** - 日志工具
- **pymysql** - 数据库连接
- **faker** - 测试数据生成

所有依赖都在 `requirements.txt` 文件中列出。

### 快速修复命令

如果只是缺少 yaml 模块，可以快速安装：

```bash
# Windows (在项目根目录)
venv\Scripts\activate
pip install pyyaml

# Linux/Mac (在项目根目录)
source venv/bin/activate
pip install pyyaml
```

### 预防措施

1. **使用虚拟环境**：避免污染系统 Python 环境
2. **提交 requirements.txt**：确保团队成员使用相同的依赖版本
3. **定期更新依赖**：`pip install -r requirements.txt --upgrade`

### 其他常见导入错误

如果遇到其他模块缺失，使用相同方法：

```bash
# 查看缺失的模块
pip list | grep 模块名

# 安装缺失的模块
pip install 模块名

# 或重新安装所有依赖
pip install -r requirements.txt
```
