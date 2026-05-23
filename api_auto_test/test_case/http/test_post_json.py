import pytest
import requests
import json
import os

# ========== 工具函数：读取JSON测试数据 ==========
def load_test_data():
    """读取JSON数据文件，返回解析后的字典"""
    # 获取当前文件所在目录，拼接JSON文件路径（避免路径问题）
    current_dir = os.path.dirname(os.path.abspath(__file__))
    json_path = os.path.join(current_dir, "test_data.json")
    
    # 读取并解析JSON
    with open(json_path, "r", encoding="utf-8") as f:
        return json.load(f)

# 加载测试数据（全局复用）
TEST_DATA = load_test_data()

# ========== pytest 测试用例 ==========
# 测试用例1：正常场景POST
def test_normal_post():
    # 从JSON数据中读取参数
    base_url = TEST_DATA["base_url"]
    common_headers = TEST_DATA["common_headers"]
    case_data = TEST_DATA["post_api_cases"]["normal_post"]
    
    # 拼接完整URL
    url = f"{base_url}{case_data['url']}"
    # 合并通用头和用例专属头
    headers = {**common_headers, **case_data["headers"]}
    json_body = case_data["json_body"]
    expected = case_data["expected"]

    # 发送请求
    response = requests.post(url=url, headers=headers, json=json_body)
    res_json = response.json()

    # 断言
    assert response.status_code == expected["status_code"], "状态码不符合预期"
    assert res_json["json"]["username"] == expected["expected_username"], "用户名返回错误"
    # JSON里无法存type，所以用字符串映射，这里做转换
    type_mapping = {"int": int, "str": str, "bool": bool}
    assert isinstance(res_json["json"]["age"], type_mapping[expected["expected_age_type"]])

# 测试用例2：参数化批量测试所有JSON中的用例
@pytest.mark.parametrize("case_name, case_data", TEST_DATA["post_api_cases"].items())
def test_post_parametrize(case_name, case_data):
    # 拼接参数
    base_url = TEST_DATA["base_url"]
    common_headers = TEST_DATA["common_headers"]
    url = f"{base_url}{case_data['url']}"
    headers = {**common_headers, **case_data["headers"]}

    # 发送请求
    response = requests.post(
        url=url,
        headers=headers,
        json=case_data["json_body"]
    )

    # 通用断言
    assert response.status_code == case_data["expected"]["status_code"], \
        f"{case_name} 状态码错误，预期{case_data['expected']['status_code']}，实际{response.status_code}"
    
    # 专属断言（自定义头场景）
    if case_name == "custom_header_post":
        res_json = response.json()
        # httpbin会把请求头转大写，下划线变连字符，所以这里要对应
        assert res_json["headers"]["X-Custom-Header"] == case_data["expected"]["expected_custom_header"]

# 测试用例3：空body场景（单独验证）
def test_empty_body_post():
    case_data = TEST_DATA["post_api_cases"]["empty_body_post"]
    url = f"{TEST_DATA['base_url']}{case_data['url']}"
    headers = {**TEST_DATA["common_headers"], **case_data["headers"]}
    
    response = requests.post(url=url, headers=headers, json=case_data["json_body"])
    assert response.json()["json"] == case_data["expected"]["expected_json"]