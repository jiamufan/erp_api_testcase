import pymongo
from typing import Dict, List, Any, Optional
from bson import ObjectId
import time
import os
import sys

# 添加项目根目录到Python路径
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.insert(0, project_root)


class MongoUtils:
    """MongoDB工具类"""

    def __init__(self):
        self.client = None
        self.db = None
        self.connect_with_retry()

    def connect_with_retry(self, max_retries=3, retry_delay=2):
        """带重试机制的MongoDB连接"""
        # 延迟导入，避免循环依赖
        from core.logger import logger_instance
        from config.config import config

        self.logger = logger_instance

        for attempt in range(max_retries):
            try:
                self.client = pymongo.MongoClient(
                    config.MONGO_URI,
                    serverSelectionTimeoutMS=5000,
                    connectTimeoutMS=5000
                )
                self.db = self.client[config.MONGO_DB]
                # 测试连接
                self.client.admin.command('ping')
                self.logger.info(f"MongoDB连接成功: {config.MONGO_DB}")
                return
            except Exception as e:
                self.logger.warning(f"MongoDB连接失败 (尝试 {attempt + 1}/{max_retries}): {e}")
                if attempt < max_retries - 1:
                    time.sleep(retry_delay)
                else:
                    self.logger.error(f"MongoDB连接最终失败: {e}")
                    # 不抛出异常，允许测试在没有数据库的情况下运行

    def disconnect(self):
        """断开MongoDB连接"""
        if self.client:
            self.client.close()
            self.logger.info("MongoDB连接已关闭")

    def get_collection(self, collection_name: str):
        """获取集合"""
        if self.db is None:
            self.connect_with_retry()
        return self.db[collection_name] if self.db else None

    def find_one(self, collection_name: str, query: Dict, **kwargs) -> Optional[Dict]:
        """查询单个文档"""
        collection = self.get_collection(collection_name)
        if collection is None:
            return None
        return collection.find_one(query, **kwargs)

    def find_many(self, collection_name: str, query: Dict = None, **kwargs) -> List[Dict]:
        """查询多个文档"""
        if query is None:
            query = {}
        collection = self.get_collection(collection_name)
        if collection is None:
            return []
        return list(collection.find(query, **kwargs))

    def insert_one(self, collection_name: str, document: Dict) -> str:
        """插入单个文档"""
        collection = self.get_collection(collection_name)
        if collection is None:
            return ""
        result = collection.insert_one(document)
        self.logger.info(f"插入文档到 {collection_name}, ID: {result.inserted_id}")
        return str(result.inserted_id)

    def insert_many(self, collection_name: str, documents: List[Dict]) -> List[str]:
        """插入多个文档"""
        collection = self.get_collection(collection_name)
        if collection is None:
            return []
        result = collection.insert_many(documents)
        self.logger.info(f"插入 {len(result.inserted_ids)} 个文档到 {collection_name}")
        return [str(id) for id in result.inserted_ids]

    def update_one(self, collection_name: str, query: Dict, update: Dict, **kwargs) -> int:
        """更新单个文档"""
        collection = self.get_collection(collection_name)
        if collection is None:
            return 0
        result = collection.update_one(query, update, **kwargs)
        self.logger.info(f"更新文档 {collection_name}, 匹配: {result.matched_count}, 修改: {result.modified_count}")
        return result.modified_count

    def update_many(self, collection_name: str, query: Dict, update: Dict, **kwargs) -> int:
        """更新多个文档"""
        collection = self.get_collection(collection_name)
        if collection is None:
            return 0
        result = collection.update_many(query, update, **kwargs)
        self.logger.info(f"更新文档 {collection_name}, 匹配: {result.matched_count}, 修改: {result.modified_count}")
        return result.modified_count

    def delete_one(self, collection_name: str, query: Dict, **kwargs) -> int:
        """删除单个文档"""
        collection = self.get_collection(collection_name)
        if collection is None:
            return 0
        result = collection.delete_one(query, **kwargs)
        self.logger.info(f"删除文档 {collection_name}, 数量: {result.deleted_count}")
        return result.deleted_count

    def delete_many(self, collection_name: str, query: Dict, **kwargs) -> int:
        """删除多个文档"""
        collection = self.get_collection(collection_name)
        if collection is None:
            return 0
        result = collection.delete_many(query, **kwargs)
        self.logger.info(f"删除文档 {collection_name}, 数量: {result.deleted_count}")
        return result.deleted_count

    def count_documents(self, collection_name: str, query: Dict = None, **kwargs) -> int:
        """统计文档数量"""
        if query is None:
            query = {}
        collection = self.get_collection(collection_name)
        if collection is None:
            return 0
        return collection.count_documents(query, **kwargs)

    # ERP业务相关方法
    def get_order_by_id(self, order_id: str) -> Optional[Dict]:
        """根据ID获取订单"""
        return self.find_one("orders", {"_id": ObjectId(order_id)})

    def get_orders_by_status(self, status: str) -> List[Dict]:
        """根据状态获取订单"""
        return self.find_many("orders", {"status": status})

    def get_inventory_by_sku(self, sku: str, warehouse_id: str = None) -> Optional[Dict]:
        """根据SKU获取库存"""
        query = {"sku": sku}
        if warehouse_id:
            query["warehouse_id"] = warehouse_id
        return self.find_one("inventory", query)

    def get_warehouse_by_code(self, warehouse_code: str) -> Optional[Dict]:
        """根据仓库代码获取仓库信息"""
        return self.find_one("warehouses", {"warehouse_code": warehouse_code})

    def get_shipment_by_tracking(self, tracking_number: str) -> Optional[Dict]:
        """根据跟踪号获取发货单"""
        return self.find_one("shipments", {"tracking_number": tracking_number})

    def get_invoice_by_number(self, invoice_number: str) -> Optional[Dict]:
        """根据发票号获取发票"""
        return self.find_one("invoices", {"invoice_number": invoice_number})

    def cleanup_test_data(self, collection_name: str, condition: Dict = None):
        """清理测试数据"""
        if condition is None:
            condition = {"is_test_data": True}
        deleted_count = self.delete_many(collection_name, condition)
        self.logger.info(f"清理测试数据: {collection_name}, 删除数量: {deleted_count}")


# 全局MongoDB工具实例
mongo_utils = MongoUtils()