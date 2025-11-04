import os
import sys

# 添加项目根目录到Python路径
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

import pytest
import allure
from core.base_test import BaseTest
from api.wdc_api import WDCAPI as wdc_api
from api.oms_api import OMSAPI as oms_api
from utils.mongo_utils import mongo_utils
from utils.allure_utils import allure_utils


@allure.feature("WDC-发货单管理")
@pytest.mark.wdc
@pytest.mark.critical
class TestShipmentManagement(BaseTest):
    """发货单管理相关测试用例"""

    @allure.story("创建发货单")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_shipment_success(self):
        """测试创建发货单成功"""
        with allure_utils.step("创建测试订单"):
            order_data = oms_api.generate_test_order_data()
            order_response = oms_api.create_order(order_data)
            order_id = order_response["data"].get("order_id")

        with allure_utils.step("准备发货单数据"):
            shipment_data = wdc_api.generate_test_shipment_data(order_id)
            allure_utils.attach_test_data(shipment_data, "发货单数据")

        with allure_utils.step("执行创建发货单"):
            response = wdc_api.create_shipment(shipment_data)

        with allure_utils.step("验证发货单创建结果"):
            self.assert_api_success(response, "发货单创建成功")
            shipment_id = response["data"].get("shipment_id")
            assert shipment_id is not None

            # 验证MongoDB中的数据
            db_shipment = mongo_utils.find_one("shipments", {"_id": shipment_id})
            assert db_shipment is not None
            assert db_shipment["order_id"] == shipment_data["order_id"]
            assert db_shipment["tracking_number"] == shipment_data["tracking_number"]

    @allure.story("发货确认")
    def test_confirm_shipment_success(self):
        """测试确认发货成功"""
        # 创建测试订单和发货单
        order_data = oms_api.generate_test_order_data()
        order_response = oms_api.create_order(order_data)
        order_id = order_response["data"].get("order_id")

        shipment_data = wdc_api.generate_test_shipment_data(order_id)
        shipment_response = wdc_api.create_shipment(shipment_data)
        shipment_id = shipment_response["data"].get("shipment_id")

        with allure_utils.step("执行发货确认"):
            response = wdc_api.confirm_shipment(shipment_id)

        with allure_utils.step("验证发货确认结果"):
            self.assert_api_success(response, "发货确认成功")

            # 验证发货单状态已更新
            db_shipment = mongo_utils.find_one("shipments", {"_id": shipment_id})
            assert db_shipment["status"] == "shipped"
            assert db_shipment["shipped_at"] is not None