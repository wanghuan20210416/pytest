# -*- coding: utf-8 -*-
"""
登录接口封装
"""
from common.base_request import BaseRequest


class LoginApi(BaseRequest):
    def __init__(self):
        super().__init__()
        # 登录接口路径
        self.login_url = "/auth/login"

    def login(self, username, password):
        """
        登录接口
        :param username: 用户名
        :param password: 密码
        :return: 响应结果
        """
        login_data = {
            "username": username,
            "password": password
        }
        return self.send_request(method="post", url=self.login_url, json=login_data)