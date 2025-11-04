import os
import sys

# 添加项目根目录到Python路径
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from typing import Dict, Any


class BaseAPI:
    """基础API类"""

    def __init__(self):
        # 延迟导入，避免循环依赖
        from utils.api_utils import ApiUtils
        from core.logger import logger_instance

        self.api_utils = ApiUtils()  # 创建实例而不是使用全局实例
        self.logger = logger_instance  # 使用实例

    def assert_status_code(self, response: Dict[str, Any], expected_code: int = 200):
        """断言状态码"""
        actual_code = response.get("status_code")
        assert actual_code == expected_code, \
            f"状态码断言失败: 期望 {expected_code}, 实际 {actual_code}"

    def assert_response_contains(self, response: Dict[str, Any], key: str, value: Any = None):
        """断言响应包含指定字段"""
        response_data = response.get("data", {})
        assert key in response_data, f"响应中缺少字段: {key}"
        if value is not None:
            actual_value = response_data.get(key)
            assert actual_value == value, \
                f"字段 {key} 值断言失败: 期望 {value}, 实际 {actual_value}"

    def assert_response_message(self, response: Dict[str, Any], expected_message: str):
        """断言响应消息"""
        response_data = response.get("data", {})
        actual_message = response_data.get("message", "")
        assert expected_message in actual_message, \
            f"消息断言失败: 期望包含 '{expected_message}', 实际 '{actual_message}'"

    def setup(self):
        """测试前置操作"""
        pass

    def teardown(self):
        """测试后置操作"""
        pass


# 确保类可以被导入
__all__ = ['BaseAPI']