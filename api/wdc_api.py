import os
import sys

# 添加项目根目录到Python路径
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from core.base_api import BaseAPI
from typing import Dict, Any, List
from config.test_data import test_data

class WDCAPI(BaseAPI):
    """仓配管理系统API"""

    def __init__(self):
        super().__init__()
        self.endpoint = "wdc"

    def create_shipment(self, shipment_data: Dict) -> Dict[str, Any]:
        """创建发货单"""
        response = self.api_utils.post(f"{self.endpoint}/shipments", json_data=shipment_data)

        # 附加到Allure报告
        self.allure_utils.attach_test_data(shipment_data, "发货单数据")
        self.allure_utils.attach_request_response(response, "创建发货单")

        return response

    def get_shipment(self, shipment_id: str) -> Dict[str, Any]:
        """获取发货单详情"""
        response = self.api_utils.get(f"{self.endpoint}/shipments/{shipment_id}")

        # 附加到Allure报告
        self.allure_utils.attach_request_response(response, "获取发货单详情")

        return response

    def update_shipment(self, shipment_id: str, update_data: Dict) -> Dict[str, Any]:
        """更新发货单"""
        response = self.api_utils.put(f"{self.endpoint}/shipments/{shipment_id}", json_data=update_data)

        # 附加到Allure报告
        self.allure_utils.attach_test_data(update_data, "发货单更新数据")
        self.allure_utils.attach_request_response(response, "更新发货单")

        return response

    def confirm_shipment(self, shipment_id: str) -> Dict[str, Any]:
        """确认发货"""
        response = self.api_utils.post(f"{self.endpoint}/shipments/{shipment_id}/confirm")

        # 附加到Allure报告
        self.allure_utils.attach_request_response(response, "确认发货")

        return response

    def cancel_shipment(self, shipment_id: str, reason: str = "测试取消") -> Dict[str, Any]:
        """取消发货"""
        cancel_data = {"reason": reason}
        response = self.api_utils.post(f"{self.endpoint}/shipments/{shipment_id}/cancel", json_data=cancel_data)

        # 附加到Allure报告
        self.allure_utils.attach_request_response(response, "取消发货")

        return response

    def get_shipments(self, filters: Dict = None) -> Dict[str, Any]:
        """获取发货单列表"""
        response = self.api_utils.get(f"{self.endpoint}/shipments", params=filters)

        # 附加到Allure报告
        self.allure_utils.attach_test_data(filters or {}, "发货单筛选条件")
        self.allure_utils.attach_request_response(response, "获取发货单列表")

        return response

    def allocate_inventory(self, allocation_data: Dict) -> Dict[str, Any]:
        """库存分配"""
        response = self.api_utils.post(f"{self.endpoint}/inventory/allocate", json_data=allocation_data)

        # 附加到Allure报告
        self.allure_utils.attach_test_data(allocation_data, "库存分配数据")
        self.allure_utils.attach_request_response(response, "库存分配")

        return response

    def get_warehouse_info(self, warehouse_id: str) -> Dict[str, Any]:
        """获取仓库信息"""
        response = self.api_utils.get(f"{self.endpoint}/warehouses/{warehouse_id}")

        # 附加到Allure报告
        self.allure_utils.attach_request_response(response, "获取仓库信息")

        return response

    def generate_test_shipment_data(self, order_id: str = None, **kwargs) -> Dict:
        """生成测试发货单数据"""
        return test_data.generate_shipment_data(order_id, **kwargs)


__all__ = ['WDCAPI']