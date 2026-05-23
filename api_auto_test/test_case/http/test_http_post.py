import pytest
import requests

# ========== 封装请求数据：把所有参数集中管理 ==========
# 基础配置（可单独抽离成配置文件，这里简化）
TEST_CONFIG = {
    "base_url": "https://httpbin.org",
    "common_headers": {  # 通用请求头，所有接口共用
        "Content-Type": "application/json",
        "User-Agent": "Pytest-API-Test/1.0",
        "Authorization": "Bearer test-token-123456"
    }
}

# 每个接口的请求数据封装成独立字典（可批量管理多个接口）
POST_API_DATA = {
    # 接口1：正常场景的POST请求
    "normal_post": {
        "url": f"{TEST_CONFIG['base_url']}/post",
        "headers": TEST_CONFIG["common_headers"],  # 复用通用头
        "json_body": {  # JSON格式的请求体
            "username": "test_pytest",
            "age": 25,
            "hobbies": ["coding", "testing"],
            "is_vip": False
        },
        # 预期结果（封装预期值，断言更清晰）
        "expected": {
            "status_code": 200,
            "expected_username": "test_pytest",
            "expected_age_type": int
        }
    },
    # 接口2：空body的POST请求
    "empty_body_post": {
        "url": f"{TEST_CONFIG['base_url']}/post",
        "headers": TEST_CONFIG["common_headers"],
        "json_body": {},
        "expected": {
            "status_code": 200,
            "expected_json": {}
        }
    },
    # 接口3：自定义头的POST请求（覆盖通用头）
    "custom_header_post": {
        "url": f"{TEST_CONFIG['base_url']}/post",
        "headers": {**TEST_CONFIG["common_headers"],  # 继承通用头
                    "X-Custom-Header": "test-custom-value"},  # 新增自定义头
        "json_body": {
            "key": "custom_value"
        },
        "expected": {
            "status_code": 200,
            "expected_custom_header": "test-custom-value"
        }
    }
}

# ========== pytest 测试用例（基于封装的数据） ==========
# 测试用例1：正常场景POST（调用封装的请求数据）
def test_normal_post():
    # 1. 从封装的data中读取请求参数
    req_data = POST_API_DATA["normal_post"]
    url = req_data["url"]
    headers = req_data["headers"]
    json_body = req_data["json_body"]
    expected = req_data["expected"]

    # 2. 发送请求（参数全部来自封装的data）
    response = requests.post(
        url=url,
        headers=headers,
        json=json_body
    )

    # 3. 断言（预期值也来自封装的data）
    assert response.status_code == expected["status_code"], "状态码不符合预期"
    res_json = response.json()
    assert res_json["json"]["username"] == expected["expected_username"], "用户名返回错误"
    assert isinstance(res_json["json"]["age"], expected["expected_age_type"]), "年龄类型错误"
    # 验证请求头是否正确传递
    assert res_json["headers"]["User-Agent"] == TEST_CONFIG["common_headers"]["User-Agent"]

# 测试用例2：空body场景POST
def test_empty_body_post():
    req_data = POST_API_DATA["empty_body_post"]
    response = requests.post(
        url=req_data["url"],
        headers=req_data["headers"],
        json=req_data["json_body"]
    )

    assert response.status_code == req_data["expected"]["status_code"]
    assert response.json()["json"] == req_data["expected"]["expected_json"], "空body返回错误"

# 测试用例3：自定义头场景POST
def test_custom_header_post():
    req_data = POST_API_DATA["custom_header_post"]
    response = requests.post(
        url=req_data["url"],
        headers=req_data["headers"],
        json=req_data["json_body"]
    )

    assert response.status_code == req_data["expected"]["status_code"]
    # 验证自定义头是否传递成功（httpbin会把请求头转成大写，下划线变连字符）
    assert res_json["headers"]["X-Custom-Header"] == req_data["expected"]["expected_custom_header"]

# ========== 进阶：参数化批量测试（基于封装的多组数据） ==========
# 提取所有接口数据做参数化（批量跑多个接口）
@pytest.mark.parametrize("api_key", POST_API_DATA.keys())
def test_post_parametrize(api_key):
    req_data = POST_API_DATA[api_key]
    response = requests.post(
        url=req_data["url"],
        headers=req_data["headers"],
        json=req_data["json_body"]
    )

    # 通用断言：所有接口都验证状态码
    assert response.status_code == req_data["expected"]["status_code"], f"{api_key} 状态码错误"
    print(f"\n{api_key} 接口测试通过！")