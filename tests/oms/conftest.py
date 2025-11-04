import pytest
import allure
from api.oms_api import OMSAPI as oms_api
from utils.mongo_utils import mongo_utils

@pytest.fixture(scope="function")
def order_test_data():
    """订单测试数据"""
    return oms_api.generate_test_order_data()

@pytest.fixture(scope="function")
def create_test_order():
    """创建测试订单fixture"""
    test_orders = []

    def _create_order(custom_data=None):
        order_data = oms_api.generate_test_order_data()
        if custom_data:
            order_data.update(custom_data)

        response = oms_api.create_order(order_data)
        if response.get("status_code") == 200:
            order_id = response["data"].get("order_id")
            test_orders.append(order_id)
            return order_id, order_data
        else:
            pytest.fail(f"创建测试订单失败: {response.get('data')}")

    yield _create_order

    # 清理测试订单
    for order_id in test_orders:
        mongo_utils.delete_one("orders", {"_id": order_id})