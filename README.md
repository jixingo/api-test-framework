# 接口自动化测试项目

## 项目介绍
基于 Python + Requests + Pytest 实现的接口自动化测试框架

## 技术栈
- Python 3.12
- Requests：发送 HTTP 请求
- Pytest：测试用例管理
- Pytest-html：生成测试报告

## 项目结构
api_test/
├── cases/                  # 测试用例
│   ├── test_user.py        # 用户相关接口测试
│   └── test_token.py       # token依赖测试
├── utils/                   # 工具类
│   └── http_util.py        # HTTP请求封装
├── reports/                 # 测试报告
│   └── report.html         # HTML测试报告
├── conftest.py              # pytest全局fixture
├── requirements.txt         # 项目依赖
└── README.md                # 项目说明

## 运行方式
```bash
# 安装依赖
pip install -r requirements.txt

# 运行所有用例
pytest cases/ -v

# 生成测试报告
pytest cases/ --html=reports/report.html --self-contained-html