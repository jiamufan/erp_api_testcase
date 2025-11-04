import os
import sys

# 添加项目根目录到Python路径
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

import pytest
import allure


class BaseTest:
    """基础测试类"""

    @classmethod
    def setup_class(cls):
        """测试类前置设置"""
        # 延迟导入，避免循环依赖
        from core.logger import logger_instance
        from utils.mongo_utils import mongo_utils

        cls.logger = logger_instance  # 使用实例而不是类
        cls.db_utils = mongo_utils

        # 注意：不再在setup_class中创建auth_api实例
        # 改为在每个测试方法中按需创建

    @classmethod
    def tearDownClass(cls):
        """测试类后置清理"""
        if hasattr(cls, 'db_utils'):
            cls.db_utils.disconnect()

    def setup_method(self):
        """测试用例前置设置"""
        test_name = self.__class__.__name__ + "." + getattr(self, '_testMethodName', 'unknown')
        self.logger.info(f"开始执行测试: {test_name}")

    def teardown_method(self):
        """测试用例后置清理"""
        test_name = self.__class__.__name__ + "." + getattr(self, '_testMethodName', 'unknown')
        self.logger.info(f"测试执行完成: {test_name}")

    def create_auth_api(self):
        """创建认证API实例"""
        from api.auth_api import AuthAPI
        return AuthAPI()

    def create_oms_api(self):
        """创建订单API实例"""
        from api.oms_api import OMSAPI
        return OMSAPI()

    def create_wdc_api(self):
        """创建仓配API实例"""
        from api.wdc_api import WDCAPI
        return WDCAPI()

    def create_ims_api(self):
        """创建库存API实例"""
        from api.ims_api import IMSAPI
        return IMSAPI()

    def create_fin_api(self):
        """创建财务API实例"""
        from api.fin_api import FINAPI
        return FINAPI()

    def assert_api_success(self, response: dict, message: str = None):
        """断言API调用成功"""
        self.assertEqual(response.get("status_code"), 200)
        response_data = response.get("data", {})
        if "success" in response_data:
            assert response_data["success"], f"API调用失败: {response_data.get('message', '')}"
        if message:
            self.assertIn(message, response_data.get("message", ""))

    def assert_equal(self, actual, expected, message: str = None):
        """断言相等"""
        if message:
            assert actual == expected, message
        else:
            assert actual == expected, f"断言失败: 期望 {expected}, 实际 {actual}"

    def assert_true(self, condition, message: str = None):
        """断言为True"""
        if message:
            assert condition, message
        else:
            assert condition, "断言失败: 期望为True"

    def assert_false(self, condition, message: str = None):
        """断言为False"""
        if message:
            assert not condition, message
        else:
            assert not condition, "断言失败: 期望为False"

    def assert_in(self, member, container, message: str = None):
        """断言包含"""
        if message:
            assert member in container, message
        else:
            assert member in container, f"断言失败: {member} 不在 {container} 中"

    # 兼容unittest断言方法
    def assertEquals(self, first, second, msg=None):
        self.assert_equal(first, second, msg)

    def assertEqual(self, first, second, msg=None):
        self.assert_equal(first, second, msg)

    def assertTrue(self, expr, msg=None):
        self.assert_true(expr, msg)

    def assertFalse(self, expr, msg=None):
        self.assert_false(expr, msg)

    def assertIn(self, member, container, msg=None):
        self.assert_in(member, container, msg)


# 确保类可以被导入
__all__ = ['BaseTest']