import os
import sys

# 添加项目根目录到Python路径
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

import pytest
import allure
from core.base_test import BaseTest
from utils.data_utils import data_utils
from utils.core_utils import random_utils


@allure.feature("简单功能测试")
class TestSimple(BaseTest):
    """简单功能测试用例，用于验证基本功能"""

    @allure.story("工具函数测试")
    def test_data_utils_functions(self):
        """测试数据工具函数"""
        # 测试随机字符串生成
        random_str = data_utils.generate_random_string(10)
        assert len(random_str) == 10
        assert random_str.isalnum()

        # 测试随机邮箱生成
        email = data_utils.generate_random_email()
        assert "@" in email
        assert "." in email

        # 测试MD5加密
        encrypted = data_utils.md5_encrypt("test")
        assert len(encrypted) == 32
        assert encrypted.isalnum()

    @allure.story("随机工具测试")
    def test_random_utils_functions(self):
        """测试随机工具函数"""
        # 测试随机数字
        number = random_utils.random_number(1, 100)
        assert 1 <= number <= 100

        # 测试随机浮点数
        float_num = random_utils.random_float(0.0, 1.0)
        assert 0.0 <= float_num <= 1.0

        # 测试随机选择
        choices = ["a", "b", "c"]
        choice = random_utils.random_choice(choices)
        assert choice in choices

    @allure.story("API实例创建测试")
    def test_api_instance_creation(self):
        """测试API实例创建"""
        # 测试创建各种API实例
        auth_api = self.create_auth_api()
        assert auth_api is not None

        oms_api = self.create_oms_api()
        assert oms_api is not None

        wdc_api = self.create_wdc_api()
        assert wdc_api is not None

        ims_api = self.create_ims_api()
        assert ims_api is not None

        fin_api = self.create_fin_api()
        assert fin_api is not None
