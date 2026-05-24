# -*- coding: utf-8 -*-
"""
pytest全局夹具，实现登录获取token，全局传递
"""
import pytest
from api.login_api import LoginApi
from common.config import TOKEN, LOGIN_USER, LOGIN_PWD
import jsonpath


@pytest.fixture(scope="session", autouse=True)
def get_token():
    """
    会话级夹具，测试前登录获取token，赋值给全局变量
    """
    login_api = LoginApi()
    response = login_api.login(LOGIN_USER, LOGIN_PWD)
    # 提取token（根据实际接口返回字段调整jsonpath路径）
    token = jsonpath.jsonpath(response.json(), "$.data.token")[0]
    # 将token赋值给全局配置
    global TOKEN
    TOKEN = token
    print(f"\n获取全局token成功：{token}")
    yield
    print("\n所有测试用例执行完毕，清除token")




@pytest.fixture(scope="session")
def setup_env():
    print("环境初始化")
    yield
    print("测试结束清理")