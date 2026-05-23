# -*- coding: utf-8 -*-
"""
用户管理接口封装（增删改查）
"""
from common.base_request import BaseRequest


class UserApi(BaseRequest):
    def __init__(self):
        super().__init__()
        self.user_list_url = "/user/list"  # 获取用户列表
        self.add_user_url = "/user/add"    # 新增用户
        self.update_user_url = "/user/update"  # 修改用户
        self.del_user_url = "/user/delete"  # 删除用户

    def get_user_list(self, page_num=1, page_size=10):
        """获取用户列表"""
        params = {
            "pageNum": page_num,
            "pageSize": page_size
        }
        return self.send_request(method="get", url=self.user_list_url, params=params)

    def add_user(self, user_data):
        """新增用户"""
        return self.send_request(method="post", url=self.add_user_url, json=user_data)

    def update_user(self, user_data):
        """修改用户"""
        return self.send_request(method="put", url=self.update_user_url, json=user_data)

    def delete_user(self, user_id):
        """删除用户"""
        params = {"id": user_id}
        return self.send_request(method="delete", url=self.del_user_url, params=params)