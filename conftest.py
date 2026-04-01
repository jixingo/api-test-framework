import pytest

def pytest_configure(config):
    """pytest启动时执行"""
    print("\n========== 接口自动化测试开始 ==========")

def pytest_unconfigure(config):
    """pytest结束时执行"""
    print("\n========== 接口自动化测试结束 ==========")

@pytest.fixture(scope="session")
def base_url():
    """全局基础 URL"""
    return "https://dummyjson.com"