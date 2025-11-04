import pytest
import os
import sys
from datetime import datetime

# 添加项目根目录到Python路径
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

# 现在导入项目模块
from core.logger import logger_instance as logger
from config.config import config
from api.auth_api import AuthAPI
from utils.data_utils import DataUtils
from utils.mongo_utils import mongo_utils
from utils.core_utils import time_utils, random_utils


def pytest_configure(config):
    """pytest配置钩子"""
    # 设置环境变量
    os.environ["ERP_ENV"] = "test"
    # 设置编码环境
    os.environ['PYTHONIOENCODING'] = 'utf-8'
    # 记录测试开始时间
    config._start_time = datetime.now()

def pytest_collection_modifyitems(items):
    """修改收集的测试项"""
    for item in items:
        # 确保测试名称正确处理中文
        if hasattr(item, 'nodeid'):
            item._nodeid = item.nodeid.encode('utf-8', 'replace').decode('utf-8')

def pytest_unconfigure(config):
    """pytest清理钩子"""
    # 记录测试结束时间
    end_time = datetime.now()
    start_time = config._start_time
    duration = end_time - start_time

    logger.info(f"测试执行完成，总耗时: {duration}")


@pytest.fixture(scope="session")
def global_setup():
    """全局测试设置"""
    logger.info("=== 开始执行ERP接口自动化测试 ===")
    logger.info(f"当前测试环境: {config.env_manager.current_env}")
    logger.info(f"MongoDB数据库: {config.MONGO_DB}")
    logger.info(f"API基础地址: {config.BASE_URL}")

    # 执行全局登录
    try:
        login_response = AuthAPI.login("test_user", "test123")
        if login_response.get("status_code") == 200:
            logger.info("全局登录成功")
        else:
            logger.warning("全局登录失败，部分测试可能受影响")
    except Exception as e:
        logger.error(f"全局登录异常: {e}")

    yield

    # 测试结束后清理
    logger.info("=== ERP接口自动化测试执行完成 ===")


@pytest.fixture(scope="function")
def cleanup_test_data():
    """清理测试数据fixture"""
    test_data_ids = {
        "orders": [],
        "inventory": [],
        "shipments": [],
        "invoices": [],
        "payments": []
    }

    yield test_data_ids

    # 测试结束后清理测试数据
    for collection, ids in test_data_ids.items():
        if ids:
            deleted_count = mongo_utils.delete_many(collection, {"_id": {"$in": ids}})
            logger.info(f"清理测试数据: {collection}, 数量: {deleted_count}")


@pytest.fixture(scope="session")
def test_environment():
    """测试环境信息"""
    return {
        "env": config.env_manager.current_env,
        "mongo_db": config.MONGO_DB,
        "base_url": config.BASE_URL,
        "api_version": config.API_VERSION
    }


@pytest.fixture(scope="session")
def time_utils_fixture():
    """提供时间工具"""
    return time_utils


@pytest.fixture(scope="session")
def data_utils_fixture():
    """提供数据工具"""
    return DataUtils


@pytest.fixture(scope="session")
def random_utils_fixture():
    """提供随机工具"""
    return random_utils


# 添加allure环境信息
def pytest_sessionstart(session):
    from config.config import config
    env_info = config.get_environment_info()

    # 确保allure-results目录存在
    os.makedirs(config.ALLURE_RESULTS_DIR, exist_ok=True)

    # 将环境信息写入allure环境文件
    with open(f"{config.ALLURE_RESULTS_DIR}/environment.properties", "w") as f:
        for key, value in env_info.items():
            f.write(f"{key}={value}\n")