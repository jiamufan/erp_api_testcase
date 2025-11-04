import os
import sys

# 添加项目根目录到Python路径
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from faker import Faker


# 延迟导入工具类，避免循环依赖
def get_data_utils():
    from utils.data_utils import data_utils
    return data_utils


def get_random_utils():
    from utils.core_utils import random_utils
    return random_utils


fake = Faker('zh_CN')


class TestData:
    """测试数据管理类"""

    # 用户测试数据
    @staticmethod
    def get_user_data(role="user"):
        """获取用户测试数据"""
        base_data = {
            "admin": {
                "username": "admin",
                "password": "admin123",
                "email": "admin@erp.com",
                "role": "admin",
                "phone": "13800000001"
            },
            "test_user": {
                "username": "test_user",
                "password": "test123",
                "email": "test@erp.com",
                "role": "user",
                "phone": "13800000002"
            }
        }
        return base_data.get(role, base_data["test_user"])

    # 订单测试数据
    @staticmethod
    def generate_order_data(**kwargs):
        """生成订单测试数据"""
        data_utils = get_data_utils()
        random_utils = get_random_utils()

        base_data = {
            "order_number": f"ORDER{fake.random_number(digits=8)}",
            "customer_name": fake.name(),
            "customer_phone": fake.phone_number(),
            "customer_email": fake.email(),
            "shipping_address": fake.address(),
            "total_amount": round(fake.random_number(digits=3) + fake.random.random(), 2),
            "items": [
                {
                    "sku": f"SKU{fake.random_number(digits=6)}",
                    "product_name": f"产品{fake.word()}",
                    "quantity": fake.random_int(min=1, max=10),
                    "price": round(fake.random_number(digits=2) + fake.random.random(), 2),
                    "total_price": round(fake.random_number(digits=2) + fake.random.random(), 2)
                }
                for _ in range(fake.random_int(min=1, max=3))
            ],
            "remark": "测试订单",
            "is_test_data": True
        }
        base_data.update(kwargs)
        return base_data

    # 库存测试数据
    @staticmethod
    def generate_inventory_data(**kwargs):
        """生成库存测试数据"""
        data_utils = get_data_utils()
        random_utils = get_random_utils()

        base_data = {
            "sku": f"SKU{fake.random_number(digits=6)}",
            "product_name": f"产品{fake.word()}",
            "warehouse_id": f"WH{fake.random_number(digits=3)}",
            "warehouse_name": f"{fake.city()}仓库",
            "quantity": fake.random_int(min=100, max=1000),
            "safety_stock": 50,
            "reserved_quantity": 0,
            "is_test_data": True
        }
        base_data.update(kwargs)
        return base_data

    # 发货单测试数据
    @staticmethod
    def generate_shipment_data(order_id=None, **kwargs):
        """生成发货单测试数据"""
        data_utils = get_data_utils()
        random_utils = get_random_utils()

        base_data = {
            "order_id": order_id or f"ORDER{fake.random_number(digits=8)}",
            "warehouse_code": f"WH{fake.random_number(digits=3)}",
            "shipping_method": fake.random_element(["express", "standard", "economy"]),
            "tracking_number": f"TR{fake.random_number(digits=12)}",
            "recipient_name": fake.name(),
            "recipient_phone": fake.phone_number(),
            "recipient_address": fake.address(),
            "packages": [
                {
                    "package_number": f"PKG{fake.random_number(digits=8)}",
                    "weight": round(fake.random.random() * 5, 2),
                    "length": fake.random_int(min=10, max=50),
                    "width": fake.random_int(min=10, max=50),
                    "height": fake.random_int(min=10, max=50)
                }
            ],
            "is_test_data": True
        }
        base_data.update(kwargs)
        return base_data

    # 发票测试数据
    @staticmethod
    def generate_invoice_data(order_id=None, **kwargs):
        """生成发票测试数据"""
        data_utils = get_data_utils()
        random_utils = get_random_utils()

        amount = round(fake.random_number(digits=3) + fake.random.random(), 2)
        tax_rate = 0.13
        tax_amount = round(amount * tax_rate, 2)

        base_data = {
            "invoice_number": f"INV{fake.random_number(digits=8)}",
            "order_id": order_id or f"ORDER{fake.random_number(digits=8)}",
            "customer_name": fake.company(),
            "customer_tax_id": f"{fake.random_number(digits=15)}",
            "amount": amount,
            "tax_rate": tax_rate,
            "tax_amount": tax_amount,
            "total_amount": round(amount + tax_amount, 2),
            "invoice_date": fake.date_this_year().isoformat(),
            "is_test_data": True
        }
        base_data.update(kwargs)
        return base_data

    # 付款测试数据
    @staticmethod
    def generate_payment_data(invoice_id=None, **kwargs):
        """生成付款测试数据"""
        data_utils = get_data_utils()
        random_utils = get_random_utils()

        base_data = {
            "invoice_id": invoice_id or f"INV{fake.random_number(digits=8)}",
            "payment_method": fake.random_element(["bank_transfer", "alipay", "wechat_pay", "credit_card"]),
            "amount": round(fake.random_number(digits=3) + fake.random.random(), 2),
            "payment_date": fake.date_this_year().isoformat(),
            "reference_number": f"REF{fake.random_number(digits=10)}",
            "remark": "测试付款",
            "is_test_data": True
        }
        base_data.update(kwargs)
        return base_data


# 全局测试数据实例
test_data = TestData()