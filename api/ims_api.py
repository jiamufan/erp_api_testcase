import os
import sys

# 添加项目根目录到Python路径
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from core.base_api import BaseAPI
from typing import Dict, Any, List
from config.test_data import test_data
from utils.data_utils import data_utils
# from utils.random_utils import random_utils



class IMSAPI(BaseAPI):
    """库存管理系统API"""

    def __init__(self):
        super().__init__()
        self.endpoint = "ims"

    def get_inventory(self, sku: str, warehouse_id: str = None) -> Dict[str, Any]:
        """获取库存信息"""
        params = {"sku": sku}
        if warehouse_id:
            params["warehouse_id"] = warehouse_id
        response = self.api_utils.get(f"{self.endpoint}/inventory", params=params)

        # 附加到Allure报告
        self.allure_utils.attach_test_data(params, "库存查询参数")
        self.allure_utils.attach_request_response(response, "获取库存信息")

        return response

    def update_inventory(self, sku: str, quantity: int, warehouse_id: str,
                         operation_type: str = "adjust", reason: str = "测试调整") -> Dict[str, Any]:
        """更新库存"""
        update_data = {
            "sku": sku,
            "quantity": quantity,
            "warehouse_id": warehouse_id,
            "operation_type": operation_type,
            "reason": reason
        }
        response = self.api_utils.put(f"{self.endpoint}/inventory", json_data=update_data)

        # 附加到Allure报告
        self.allure_utils.attach_test_data(update_data, "库存更新数据")
        self.allure_utils.attach_request_response(response, "更新库存")

        return response

    def get_inventory_history(self, sku: str, warehouse_id: str = None,
                              start_date: str = None, end_date: str = None) -> Dict[str, Any]:
        """获取库存历史"""
        params = {"sku": sku}
        if warehouse_id:
            params["warehouse_id"] = warehouse_id
        if start_date:
            params["start_date"] = start_date
        if end_date:
            params["end_date"] = end_date
        response = self.api_utils.get(f"{self.endpoint}/inventory/history", params=params)

        # 附加到Allure报告
        self.allure_utils.attach_test_data(params, "库存历史查询参数")
        self.allure_utils.attach_request_response(response, "获取库存历史")

        return response

    def batch_update_inventory(self, updates: List[Dict]) -> Dict[str, Any]:
        """批量更新库存"""
        response = self.api_utils.post(f"{self.endpoint}/inventory/batch", json_data=updates)

        # 附加到Allure报告
        self.allure_utils.attach_test_data({"batch_count": len(updates)}, "批量库存更新信息")
        self.allure_utils.attach_request_response(response, "批量更新库存")

        return response

    def get_low_stock_alerts(self, threshold: int = 10) -> Dict[str, Any]:
        """获取低库存预警"""
        params = {"threshold": threshold}
        response = self.api_utils.get(f"{self.endpoint}/alerts/low-stock", params=params)

        # 附加到Allure报告
        self.allure_utils.attach_request_response(response, "获取低库存预警")

        return response

    def generate_test_inventory_data(self, **kwargs) -> Dict:
        """生成测试库存数据"""
        return test_data.generate_inventory_data(**kwargs)


__all__ = ['IMSAPI']