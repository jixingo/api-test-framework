# cases/test_login.py
import json
import pytest
import requests
from utils.http_util import HTTPClient

# 读取 JSON 数据文件
with open("data/login_data.json", encoding="utf-8") as f:
    login_data = json.load(f)

@pytest.mark.parametrize("data", login_data)
def test_login(data):
    """数据驱动登录测试"""
    url = "https://httpbin.org/post"
    payload = {
        "username": data["username"],
        "password": data["password"]
    }
    response = requests.post(url, json=payload)
    
    # 断言状态码
    assert response.status_code == data["expected_status"]
    
    # 可选：断言返回的 JSON 中包含用户名
    resp_json = response.json()
    assert resp_json["json"]["username"] == data["username"]
    
    # 打印测试描述，便于查看
    print(f"✅ {data['description']} 测试通过")