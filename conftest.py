import pytest
import allure
import os
import sys

# 添加项目根目录到Python路径
project_root = os.path.dirname(os.path.abspath(__file__))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from core.logger import logger_instance as logger
from config.config import config


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """处理测试结果并附加到Allure报告"""
    outcome = yield
    rep = outcome.get_result()

    # 只在测试失败时附加日志
    if rep.when == "call" and rep.failed:
        try:
            # 可以在这里附加更多信息到Allure报告
            allure.attach(
                f"测试失败: {rep.nodeid}\n错误信息: {rep.longreprtext}",
                name="测试失败详情",
                attachment_type=allure.attachment_type.TEXT
            )
        except Exception as e:
            logger.warning(f"附加测试失败信息到Allure报告时出错: {e}")

def pytest_collection_modifyitems(config, items):
    """修改收集的测试项"""
    for item in items:
        # 为所有测试项添加功能标签
        if "oms" in item.nodeid:
            item.add_marker(pytest.mark.oms)
        elif "wdc" in item.nodeid:
            item.add_marker(pytest.mark.wdc)
        elif "ims" in item.nodeid:
            item.add_marker(pytest.mark.ims)
        elif "fin" in item.nodeid:
            item.add_marker(pytest.mark.fin)
        elif "auth" in item.nodeid:
            item.add_marker(pytest.mark.auth)