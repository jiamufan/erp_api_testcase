import os
import sys

# 添加项目根目录到Python路径
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

import pytest
import allure
from core.base_test import BaseTest
from utils.mongo_utils import mongo_utils
from utils.data_utils import data_utils
from utils.core_utils import random_utils


@allure.feature("OMS-订单创建")
@pytest.mark.oms
@pytest.mark.critical
class TestOrderCreation(BaseTest):
    """订单创建相关测试用例"""

    @allure.story("创建订单")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_order_success(self):
        """测试创建订单成功"""
        # 创建API实例
        oms_api = self.create_oms_api()

        with allure.step("准备测试订单数据"):
            order_data = {
                "order_number": f"TEST{random_utils.random_number(100000, 999999)}",
                "customer_name": f"测试客户_{data_utils.generate_random_chinese_string(3)}",
                "customer_phone": data_utils.generate_random_phone(),
                "total_amount": random_utils.random_float(100, 1000, 2),
                "items": [
                    {
                        "sku": f"SKU{random_utils.random_number(1000, 9999)}",
                        "product_name": f"测试产品_{data_utils.generate_random_chinese_string(4)}",
                        "quantity": random_utils.random_number(1, 10),
                        "price": random_utils.random_float(10, 100, 2)
                    }
                ],
                "shipping_address": f"测试地址_{data_utils.generate_random_chinese_string(10)}",
                "is_test_data": True
            }

        with allure.step("执行创建订单请求"):
            response = oms_api.create_order(order_data)

        with allure.step("验证订单创建结果"):
            self.assert_api_success(response, "订单创建成功")
            order_id = response["data"].get("order_id")
            assert order_id is not None

            # 验证MongoDB中的数据
            db_order = mongo_utils.get_order_by_id(order_id)
            assert db_order is not None
            assert db_order["order_number"] == order_data["order_number"]
            assert db_order["customer_name"] == order_data["customer_name"]