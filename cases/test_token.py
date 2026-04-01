# cases/test_token.py
import pytest
from utils.http_util import HTTPClient

class TestToken:
    token = None

    def test_login(self, base_url):
        """登录接口，获取 accessToken"""
        client = HTTPClient(base_url)
        login_data = {
            "username": "emilys",
            "password": "emilyspass"
        }
        resp = client.post("/auth/login", json=login_data)
        assert resp.status_code == 200
        resp_json = resp.json()
        # 修正：从 accessToken 字段提取 token
        TestToken.token = resp_json["accessToken"]
        print(f"✅ 登录成功，获取 token: {TestToken.token}")

    def test_get_user_info(self, base_url):
        """使用 token 获取用户信息"""
        assert TestToken.token is not None, "请先执行登录接口获取 token"
        client = HTTPClient(base_url)
        headers = {"Authorization": f"Bearer {TestToken.token}"}
        resp = client.get("/auth/me", headers=headers)
        assert resp.status_code == 200
        # 可选：验证返回的用户名
        user_data = resp.json()
        assert user_data["username"] == "emilys"
        print("✅ 带 token 的请求成功")