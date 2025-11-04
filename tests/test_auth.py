import os
import sys

# 添加项目根目录到Python路径
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

import pytest
import allure
from core.base_test import BaseTest
from api.auth_api import AuthAPI  # 导入类而不是实例
from utils.data_utils import data_utils
# from utils.random_utils import random_utils


@allure.feature("认证管理")
class TestAuth(BaseTest):
    """认证相关测试用例"""

    @allure.story("用户登录")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_login_success(self):
        """测试用户登录成功"""
        # 使用测试账号登录
        username = "18736358631"
        password = "Hf123456"

        # 创建AuthAPI实例
        auth_api = AuthAPI()
        response = auth_api.login(username, password)

        # 断言登录成功
        self.assert_api_success(response, "登录成功")
        self.assert_response_contains(response, "token")
        token = response["data"].get("token")
        assert token is not None
        assert len(token) > 0

    @allure.story("用户登录")
    def test_login_failure_wrong_password(self):
        """测试密码错误登录失败"""
        username = "test_user"
        wrong_password = "wrong_password"

        auth_api = AuthAPI()
        response = auth_api.login(username, wrong_password)

        # 断言登录失败
        self.assertEqual(response.get("status_code"), 401)
        self.assertIn("用户名或密码错误", response.get("data", {}).get("message", ""))