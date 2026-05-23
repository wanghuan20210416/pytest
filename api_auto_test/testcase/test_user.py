# -*- coding: utf-8 -*-
"""
用户管理接口测试用例
"""
import pytest
import json
from api.user_api import UserApi
import jsonpath


class TestUser:
    user_api = UserApi()
    # 读取测试数据
    with open("data/user_data.json", "r", encoding="utf-8") as f:
        user_data = json.load(f)

    def test_get_user_list(self):
        """测试获取用户列表"""
        response = self.user_api.get_user_list(1, 10)
        assert response.status_code == 200
        result = response.json()
        assert result["code"] == 200
        # 断言列表数据存在
        assert len(jsonpath.jsonpath(result, "$.data.list")[0]) >= 0

    @pytest.mark.parametrize("data", user_data["add_user_success"])
    def test_add_user_success(self, data):
        """测试新增用户成功"""
        response = self.user_api.add_user(data)
        result = response.json()
        assert result["code"] == 200
        assert result["msg"] == "新增用户成功"

    @pytest.mark.parametrize("data", user_data["add_user_fail"])
    def test_add_user_fail(self, data):
        """测试新增用户失败（参数异常）"""
        # 剔除desc字段，仅保留请求参数
        req_data = {k: v for k, v in data.items() if k != "desc"}
        response = self.user_api.add_user(req_data)
        result = response.json()
        assert result["code"] == 500
        assert data["desc"] in result["msg"]

    def test_update_user(self):
        """测试修改用户"""
        # 先新增用户，再修改
        add_data = {
            "username": "test_update",
            "nickname": "待修改用户",
            "phone": "13800138004",
            "email": "test_update@test.com",
            "roleId": 2,
            "status": 1
        }
        add_resp = self.user_api.add_user(add_data)
        user_id = jsonpath.jsonpath(add_resp.json(), "$.data.id")[0]
        # 修改用户数据
        update_data = add_data.copy()
        update_data["id"] = user_id
        update_data["nickname"] = "已修改用户"
        update_data["status"] = 0
        # 发送修改请求
        update_resp = self.user_api.update_user(update_data)
        assert update_resp.json()["code"] == 200

    def test_delete_user(self):
        """测试删除用户"""
        # 先新增用户，再删除
        add_data = {
            "username": "test_delete",
            "nickname": "待删除用户",
            "phone": "13800138005",
            "email": "test_delete@test.com",
            "roleId": 2,
            "status": 1
        }
        add_resp = self.user_api.add_user(add_data)
        user_id = jsonpath.jsonpath(add_resp.json(), "$.data.id")[0]
        # 发送删除请求
        del_resp = self.user_api.delete_user(user_id)
        assert del_resp.json()["code"] == 200