import os
import sys

# 添加项目根目录到Python路径
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

import pytest
import allure
from core.base_test import BaseTest
from api.ims_api import ims_api
from utils.mongo_utils import mongo_utils
from utils.allure_utils import allure_utils


@allure.feature("IMS-库存管理")
@pytest.mark.ims
@pytest.mark.critical
class TestInventoryManagement(BaseTest):
    """库存管理相关测试用例"""

    @allure.story("库存查询")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_inventory_success(self):
        """测试获取库存信息成功"""
        with allure_utils.step("准备测试库存数据"):
            inventory_data = ims_api.generate_test_inventory_data()
            # 设置库存
            response = ims_api.update_inventory(
                inventory_data["sku"],
                inventory_data["quantity"],
                inventory_data["warehouse_id"],
                "set",
                "测试设置库存"
            )
            self.assert_api_success(response)

        with allure_utils.step("查询库存信息"):
            response = ims_api.get_inventory(
                inventory_data["sku"],
                inventory_data["warehouse_id"]
            )

        with allure_utils.step("验证库存信息"):
            self.assert_api_success(response)
            self.assert_response_contains(response, "sku", inventory_data["sku"])
            self.assert_response_contains(response, "warehouse_id", inventory_data["warehouse_id"])
            self.assert_response_contains(response, "quantity", inventory_data["quantity"])

    @allure.story("库存更新")
    def test_update_inventory_increase(self):
        """测试增加库存"""
        inventory_data = ims_api.generate_test_inventory_data()
        original_quantity = inventory_data["quantity"]

        # 设置初始库存
        ims_api.update_inventory(
            inventory_data["sku"],
            original_quantity,
            inventory_data["warehouse_id"],
            "set",
            "测试设置库存"
        )

        with allure_utils.step("执行库存增加操作"):
            increase_amount = 50
            response = ims_api.update_inventory(
                inventory_data["sku"],
                increase_amount,
                inventory_data["warehouse_id"],
                "in",
                "测试入库"
            )

        with allure_utils.step("验证库存增加结果"):
            self.assert_api_success(response, "库存更新成功")

            # 验证库存数量
            db_inventory = mongo_utils.find_one("inventory", {
                "sku": inventory_data["sku"],
                "warehouse_id": inventory_data["warehouse_id"]
            })
            expected_quantity = original_quantity + increase_amount
            assert db_inventory["quantity"] == expected_quantity