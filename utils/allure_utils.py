import allure
import json
from typing import Dict, Any
from core.logger import logger_instance


class AllureUtils:
    """Allure报告工具类"""

    @staticmethod
    def attach_request_response(response_data: Dict[str, Any], request_name: str = "API请求"):
        """附加请求和响应信息到Allure报告"""
        if "request" in response_data:
            allure.attach(
                json.dumps(response_data["request"], ensure_ascii=False, indent=2),
                name=f"{request_name} - 请求",
                attachment_type=allure.attachment_type.JSON
            )

        if "status_code" in response_data:
            allure.attach(
                f"状态码: {response_data['status_code']}\n\n响应数据:\n{json.dumps(response_data.get('data', {}), ensure_ascii=False, indent=2)}",
                name=f"{request_name} - 响应",
                attachment_type=allure.attachment_type.TEXT
            )

    @staticmethod
    def attach_test_data(test_data: Dict[str, Any], data_name: str = "测试数据"):
        """附加测试数据到Allure报告"""
        allure.attach(
            json.dumps(test_data, ensure_ascii=False, indent=2),
            name=data_name,
            attachment_type=allure.attachment_type.JSON
        )

    @staticmethod
    def attach_screenshot(screenshot_path: str, screenshot_name: str = "截图"):
        """附加截图到Allure报告"""
        try:
            with open(screenshot_path, "rb") as f:
                allure.attach(
                    f.read(),
                    name=screenshot_name,
                    attachment_type=allure.attachment_type.PNG
                )
        except Exception as e:
            logger_instance.warning(f"附加截图失败: {e}")

    @staticmethod
    def attach_text(text: str, text_name: str = "文本信息"):
        """附加文本信息到Allure报告"""
        allure.attach(
            text,
            name=text_name,
            attachment_type=allure.attachment_type.TEXT
        )

    @staticmethod
    def step(step_name: str):
        """Allure步骤装饰器"""
        return allure.step(step_name)


# 全局Allure工具实例
allure_utils = AllureUtils()