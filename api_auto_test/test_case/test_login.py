# -*- coding: utf-8 -*-
"""
登录接口测试用例
"""
import pytest
from api.login_api import LoginApi
from common.config import LOGIN_USER, LOGIN_PWD


class TestLogin:
    login_api = LoginApi()

    def test_login_success(self):
        """测试登录成功"""
        response = self.login_api.login(LOGIN_USER, LOGIN_PWD)
        # 断言响应状态码
        assert response.status_code == 200
        # 断言业务状态码
        result = response.json()
        assert result["code"] == 200
        assert result["msg"] == "登录成功"
        # 断言token存在
        assert result["data"]["token"] is not None

    @pytest.mark.parametrize("username,password,expect_msg", [
        ("admin", "12345678", "密码错误"),
        ("test", "123456", "用户名不存在"),
        ("", "123456", "用户名不能为空")
    ])
    def test_login_fail(self, username, password, expect_msg):
        """测试登录失败场景"""
        response = self.login_api.login(username, password)
        result = response.json()
        assert result["msg"] == expect_msg