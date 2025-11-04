import os
import sys

# 添加项目根目录到Python路径
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from core.base_api import BaseAPI
from typing import Dict, Any, List


class OMSAPI(BaseAPI):
    """订单管理系统API"""

    def __init__(self):
        super().__init__()
        self.endpoint = "oms"

    def create_order(self, order_data: Dict) -> Dict[str, Any]:
        """创建订单"""
        return self.api_utils.post(f"{self.endpoint}/orders", json_data=order_data)

    def get_order(self, order_id: str) -> Dict[str, Any]:
        """获取订单详情"""
        return self.api_utils.get(f"{self.endpoint}/orders/{order_id}")

    def update_order(self, order_id: str, update_data: Dict) -> Dict[str, Any]:
        """更新订单"""
        return self.api_utils.put(f"{self.endpoint}/orders/{order_id}", json_data=update_data)

    def cancel_order(self, order_id: str, reason: str = "测试取消") -> Dict[str, Any]:
        """取消订单"""
        cancel_data = {"reason": reason}
        return self.api_utils.post(f"{self.endpoint}/orders/{order_id}/cancel", json_data=cancel_data)

    def get_orders(self, filters: Dict = None) -> Dict[str, Any]:
        """获取订单列表"""
        return self.api_utils.get(f"{self.endpoint}/orders", params=filters)

    def batch_create_orders(self, orders_data: List[Dict]) -> Dict[str, Any]:
        """批量创建订单"""
        return self.api_utils.post(f"{self.endpoint}/orders/batch", json_data=orders_data)

    def get_order_status(self, order_id: str) -> Dict[str, Any]:
        """获取订单状态"""
        return self.api_utils.get(f"{self.endpoint}/orders/{order_id}/status")


__all__ = ['OMSAPI']