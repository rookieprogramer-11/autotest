# 快速修复指南

## 一键安装所有依赖

如果遇到多个模块缺失的问题，可以使用以下命令一键安装所有依赖：

### Windows

```bash
# 使用国内镜像源安装所有依赖
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

或者运行脚本：

```bash
install_with_mirror.bat
```

### Linux/Mac

```bash
# 使用国内镜像源安装所有依赖
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

## 常见缺失的模块和插件

### 核心模块

```bash
# YAML支持
pip install pyyaml -i https://pypi.tuna.tsinghua.edu.cn/simple

# 环境变量支持
pip install python-dotenv -i https://pypi.tuna.tsinghua.edu.cn/simple

# 数据库支持
pip install pymysql -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### Pytest 插件

```bash
# 代码覆盖率
pip install pytest-cov -i https://pypi.tuna.tsinghua.edu.cn/simple

# Allure报告
pip install allure-pytest -i https://pypi.tuna.tsinghua.edu.cn/simple

# HTML报告
pip install pytest-html -i https://pypi.tuna.tsinghua.edu.cn/simple

# 失败重试
pip install pytest-rerunfailures -i https://pypi.tuna.tsinghua.edu.cn/simple

# 超时控制
pip install pytest-timeout -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### 一键安装所有插件（推荐）

```bash
# 安装所有pytest插件
pip install pytest-cov allure-pytest pytest-html pytest-rerunfailures pytest-timeout pytest-xdist -i https://pypi.tuna.tsinghua.edu.cn/simple
```

**插件说明：**

- `pytest-cov` - 代码覆盖率
- `allure-pytest` - Allure 报告
- `pytest-html` - HTML 报告
- `pytest-rerunfailures` - 失败重试
- `pytest-timeout` - 超时控制
- `pytest-xdist` - 并行测试

## 验证安装

安装完成后，运行以下命令验证：

```bash
# 验证pytest配置
pytest --collect-only -q

# 如果显示 "collected X items" 且没有错误，说明配置正确
```

## 国内镜像源

如果网络连接有问题，可以使用以下国内镜像源：

- **清华镜像**：`https://pypi.tuna.tsinghua.edu.cn/simple`
- **阿里云镜像**：`https://mirrors.aliyun.com/pypi/simple`
- **中科大镜像**：`https://pypi.mirrors.ustc.edu.cn/simple`

使用方法：

```bash
pip install 包名 -i https://pypi.tuna.tsinghua.edu.cn/simple
```

## 完整安装命令（推荐）

```bash
# 1. 卸载可能冲突的包
pip uninstall django-dotenv dotenv -y

# 2. 安装所有依赖（使用国内镜像源）
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple

# 3. 安装所有pytest插件（如果requirements.txt中没有）
pip install pytest-cov allure-pytest pytest-html pytest-rerunfailures pytest-timeout pytest-xdist -i https://pypi.tuna.tsinghua.edu.cn/simple

# 4. 验证安装
pytest --collect-only -q
```

## 常见错误快速修复

如果遇到以下错误，直接运行对应的安装命令：

| 错误信息                                         | 解决方案                                                                                                  |
| ------------------------------------------------ | --------------------------------------------------------------------------------------------------------- |
| `ModuleNotFoundError: No module named 'yaml'`    | `pip install pyyaml -i https://pypi.tuna.tsinghua.edu.cn/simple`                                          |
| `ModuleNotFoundError: No module named 'pymysql'` | `pip install pymysql -i https://pypi.tuna.tsinghua.edu.cn/simple`                                         |
| `ImportError: cannot import name 'load_dotenv'`  | `pip uninstall django-dotenv -y && pip install python-dotenv -i https://pypi.tuna.tsinghua.edu.cn/simple` |
| `error: unrecognized arguments: --cov`           | `pip install pytest-cov -i https://pypi.tuna.tsinghua.edu.cn/simple`                                      |
| `error: unrecognized arguments: --alluredir`     | `pip install allure-pytest -i https://pypi.tuna.tsinghua.edu.cn/simple`                                   |
| `ERROR: Unknown config option: reruns`           | `pip install pytest-rerunfailures -i https://pypi.tuna.tsinghua.edu.cn/simple`                            |
| `ERROR: Unknown config option: timeout`          | `pip install pytest-timeout -i https://pypi.tuna.tsinghua.edu.cn/simple`                                  |
| `ERROR: file or directory not found: #`          | 修复 `pytest.ini` 中的行内注释，将注释移到单独的行                                                        |
| `ModuleNotFoundError: No module named 'faker'`   | `pip install faker -i https://pypi.tuna.tsinghua.edu.cn/simple`                                           |

## 如果还有问题

查看详细的问题排查指南：`TROUBLESHOOTING.md`
