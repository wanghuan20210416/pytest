#基础请求封装
# -*- coding: utf-8 -*-
"""
基础请求封装，统一处理请求、响应、token携带
"""
import requests
from common.config import BASE_URL, HEADERS, TOKEN


class BaseRequest:
    def __init__(self):
        self.base_url = BASE_URL
        self.headers = HEADERS.copy()
        # 全局携带token
        if TOKEN:
            self.headers["Authorization"] = f"Bearer {TOKEN}"

    def send_request(self, method, url, **kwargs):
        """
        统一发送请求方法
        :param method: 请求方式（get/post/put/delete）
        :param url: 接口路径
        :param kwargs: 请求参数、请求体等
        :return: 响应对象
        """
        # 拼接完整接口地址
        full_url = self.base_url + url
        # 发送请求
        try:
            response = requests.request(method=method, url=full_url, headers=self.headers, **kwargs)
            return response
        except Exception as e:
            print(f"请求异常：{e}")
            raise