import pytest
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.http_util import HTTPClient

@pytest.fixture
def client():
    """每个用例都用这个客户端"""
    return HTTPClient("https://httpbin.org")

def test_get_ip(client):
    resp = client.get("/ip")
    assert resp.status_code == 200
    assert "origin" in resp.json()
    print("获取IP测试通过")

def test_post_data(client):
    data = {"name": "test", "age": 18}
    resp = client.post("/post", json=data)
    assert resp.status_code == 200
    json_data = resp.json()
    assert json_data["json"]["name"] == "test"
    assert json_data["json"]["age"] == 18
    print("POST数据测试通过")

def test_get_headers(client):
    headers = {"User-Agent": "pytest-test/1.0"}
    resp = client.get("/headers", headers=headers)
    assert resp.status_code == 200
    assert "User-Agent" in resp.json()["headers"]
    print("请求头测试通过")

if __name__ == "__main__":
    pytest.main(["-v", __file__])
