import os
import sys

# 添加项目根目录到Python路径
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from core.base_api import BaseAPI
from typing import Dict, Any, List
from config.test_data import test_data
# from utils.random_utils import random_utils



class FINAPI(BaseAPI):
    """财务管理系统API"""

    def __init__(self):
        super().__init__()
        self.endpoint = "fin"

    def create_invoice(self, invoice_data: Dict) -> Dict[str, Any]:
        """创建发票"""
        response = self.api_utils.post(f"{self.endpoint}/invoices", json_data=invoice_data)

        # 附加到Allure报告
        self.allure_utils.attach_test_data(invoice_data, "发票数据")
        self.allure_utils.attach_request_response(response, "创建发票")

        return response

    def get_invoice(self, invoice_id: str) -> Dict[str, Any]:
        """获取发票详情"""
        response = self.api_utils.get(f"{self.endpoint}/invoices/{invoice_id}")

        # 附加到Allure报告
        self.allure_utils.attach_request_response(response, "获取发票详情")

        return response

    def update_invoice(self, invoice_id: str, update_data: Dict) -> Dict[str, Any]:
        """更新发票"""
        response = self.api_utils.put(f"{self.endpoint}/invoices/{invoice_id}", json_data=update_data)

        # 附加到Allure报告
        self.allure_utils.attach_test_data(update_data, "发票更新数据")
        self.allure_utils.attach_request_response(response, "更新发票")

        return response

    def get_invoices(self, filters: Dict = None) -> Dict[str, Any]:
        """获取发票列表"""
        response = self.api_utils.get(f"{self.endpoint}/invoices", params=filters)

        # 附加到Allure报告
        self.allure_utils.attach_test_data(filters or {}, "发票筛选条件")
        self.allure_utils.attach_request_response(response, "获取发票列表")

        return response

    def create_payment(self, payment_data: Dict) -> Dict[str, Any]:
        """创建付款记录"""
        response = self.api_utils.post(f"{self.endpoint}/payments", json_data=payment_data)

        # 附加到Allure报告
        self.allure_utils.attach_test_data(payment_data, "付款数据")
        self.allure_utils.attach_request_response(response, "创建付款记录")

        return response

    def get_payment(self, payment_id: str) -> Dict[str, Any]:
        """获取付款记录详情"""
        response = self.api_utils.get(f"{self.endpoint}/payments/{payment_id}")

        # 附加到Allure报告
        self.allure_utils.attach_request_response(response, "获取付款记录详情")

        return response

    def get_financial_report(self, report_type: str, start_date: str, end_date: str) -> Dict[str, Any]:
        """获取财务报表"""
        params = {
            "report_type": report_type,
            "start_date": start_date,
            "end_date": end_date
        }
        response = self.api_utils.get(f"{self.endpoint}/reports", params=params)

        # 附加到Allure报告
        self.allure_utils.attach_test_data(params, "财务报表查询参数")
        self.allure_utils.attach_request_response(response, "获取财务报表")

        return response

    def generate_test_invoice_data(self, **kwargs) -> Dict:
        """生成测试发票数据"""
        return test_data.generate_invoice_data(**kwargs)

    def generate_test_payment_data(self, invoice_id: str = None, **kwargs) -> Dict:
        """生成测试付款数据"""
        return test_data.generate_payment_data(invoice_id, **kwargs)


__all__ = ['FINAPI']