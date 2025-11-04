import os
from typing import Dict, Any


class EnvironmentConfig:
    """环境配置基类"""

    def __init__(self, env_name: str):
        self.env_name = env_name
        self._load_config()

    def _load_config(self):
        """加载环境配置"""
        env_prefix = f"ERP_{self.env_name.upper()}_"

        # MongoDB配置
        self.MONGO_URI = os.getenv(f"{env_prefix}MONGO_URI", "mongodb://localhost:27017/")
        self.MONGO_DB = os.getenv(f"{env_prefix}MONGO_DB", f"erp_{self.env_name}")

        # API配置
        self.BASE_URL = os.getenv(f"{env_prefix}BASE_URL", "http://localhost:8000")
        self.API_VERSION = os.getenv(f"{env_prefix}API_VERSION", "v1")

        # 测试配置
        self.TEST_TIMEOUT = int(os.getenv(f"{env_prefix}TEST_TIMEOUT", "30"))
        self.TEST_RETRY_COUNT = int(os.getenv(f"{env_prefix}TEST_RETRY_COUNT", "3"))

        # 报告配置
        self.REPORT_PATH = os.getenv(f"{env_prefix}REPORT_PATH", "reports")
        self.LOG_LEVEL = os.getenv(f"{env_prefix}LOG_LEVEL", "INFO")

        # Allure配置
        self.ALLURE_RESULTS_DIR = os.getenv("ALLURE_RESULTS_DIR", "reports/allure-results")
        self.ALLURE_REPORT_DIR = os.getenv("ALLURE_REPORT_DIR", "reports/allure-report")


class TestEnvironment(EnvironmentConfig):
    """测试环境配置"""

    def __init__(self):
        super().__init__("test")


class PreProductionEnvironment(EnvironmentConfig):
    """预发环境配置"""

    def __init__(self):
        super().__init__("pre")


class ProductionEnvironment(EnvironmentConfig):
    """生产环境配置"""

    def __init__(self):
        super().__init__("prod")


class EnvironmentManager:
    """环境管理器"""

    def __init__(self):
        self.current_env = os.getenv("ERP_ENV", "test").lower()
        self._environments = {
            "test": TestEnvironment(),
            "pre": PreProductionEnvironment(),
            "prod": ProductionEnvironment()
        }
        print("self.current_env", self.current_env)

    def get_environment(self) -> EnvironmentConfig:
        """获取当前环境配置"""
        return self._environments.get(self.current_env, self._environments["test"])

    def set_environment(self, env_name: str):
        """设置当前环境"""
        if env_name in self._environments:
            self.current_env = env_name
        else:
            raise ValueError(f"不支持的环境: {env_name}")

    def get_all_environments(self) -> Dict[str, EnvironmentConfig]:
        """获取所有环境配置"""
        return self._environments


# 全局环境管理器实例
env_manager = EnvironmentManager()