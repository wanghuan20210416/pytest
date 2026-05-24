# 企业级接口自动化测试框架（进阶版）
# 适用人群：3-6年测试工程师，准备面试自动化/高级测试岗位
# 技术栈：Python + requests + pytest + Allure + 日志封装 + CI
# 一、企业级项目目录结构

# api_auto_framework/
# │
# ├── config/
# │   ├── config.yaml
# │   └── env.yaml
# │
# ├── common/
# │   ├── request_util.py
# │   ├── logger_util.py
# │   ├── assert_util.py
# │   ├── yaml_util.py
# │   └── token_util.py
# │
# ├── data/
# │   └── login_data.yaml
# │
# ├── testcases/
# │   └── test_login.py
# │
# ├── report/
# │
# ├── logs/
# │
# ├── conftest.py
# ├── run.py
# └── requirements.txt

# 二、核心能力说明（面试可讲）
# 1. 二次封装 requests，实现统一请求入口
# 2. 使用 logging 模块实现日志分级管理
# 3. 封装断言方法，统一断言格式
# 4. 使用 YAML 实现数据驱动测试
# 5. 通过 conftest.py 实现全局前置后置
# 6. 集成 Allure 生成可视化测试报告
# 7. 接入 Jenkins / GitHub Actions 实现 CI 自动执行
# 三、关键代码示例
# 1. request_util.py（支持 token 自动携带）

import requests

class RequestUtil:

    def __init__(self):
        self.session = requests.Session()

    def send_request(self, method, url, **kwargs):
        response = self.session.request(method=method, url=url, **kwargs)
        return response

# 2. logger_util.py（日志封装示例）

import logging

def get_logger():
    logger = logging.getLogger()
    logger.setLevel(logging.INFO)
    return logger

# 3. conftest.py（全局前置示例）

import pytest

@pytest.fixture(scope="session")
def setup_env():
    print("环境初始化")
    yield
    print("测试结束清理")

# 四、Allure 集成说明
# 安装：pip install allure-pytest
# 运行：pytest --alluredir=./report
# 生成报告：allure serve report
# 五、CI 集成思路（面试讲解要点）
# 1. 代码提交触发流水线
# 2. 自动安装依赖
# 3. 执行 pytest
# 4. 生成 Allure 报告
# 5. 发送执行结果通知
# 六、简历写法（可直接使用）
# 负责从0到1搭建企业级接口自动化测试框架，基于 Python + requests + pytest 实现分层架构设计，支持数据驱动、日志封装、Token 管理及 Allure 可视化报告，并集成 CI 持续集成流程。
# 七、下一步高级升级方向
# 1. 接入数据库校验
# 2. Mock 服务集成
# 3. 多环境切换管理
# 4. 性能测试基础（Locust）
# 5. Docker 容器化执行