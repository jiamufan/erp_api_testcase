import os
from typing import Dict, Any
from .environments import env_manager


class Config:
    """配置管理类"""

    def __init__(self):
        self.env_manager = env_manager
        self.current_env = self.env_manager.get_environment()

    @property
    def MONGO_URI(self) -> str:
        return self.current_env.MONGO_URI

    @property
    def MONGO_DB(self) -> str:
        return self.current_env.MONGO_DB

    @property
    def BASE_URL(self) -> str:
        return self.current_env.BASE_URL

    @property
    def API_VERSION(self) -> str:
        return self.current_env.API_VERSION

    @property
    def TEST_TIMEOUT(self) -> int:
        return self.current_env.TEST_TIMEOUT

    @property
    def TEST_RETRY_COUNT(self) -> int:
        return self.current_env.TEST_RETRY_COUNT

    @property
    def REPORT_PATH(self) -> str:
        return self.current_env.REPORT_PATH

    @property
    def LOG_LEVEL(self) -> str:
        return self.current_env.LOG_LEVEL

    @property
    def ALLURE_RESULTS_DIR(self) -> str:
        return self.current_env.ALLURE_RESULTS_DIR

    @property
    def ALLURE_REPORT_DIR(self) -> str:
        return self.current_env.ALLURE_REPORT_DIR

    def get_api_url(self, endpoint: str) -> str:
        """获取完整的API URL"""
        return f"{self.BASE_URL}/api/{self.API_VERSION}/{endpoint.lstrip('/')}"

    def switch_environment(self, env_name: str):
        """切换环境"""
        self.env_manager.set_environment(env_name)
        self.current_env = self.env_manager.get_environment()

    def get_environment_info(self) -> Dict[str, Any]:
        """获取环境信息"""
        return {
            "current_env": self.env_manager.current_env,
            "mongo_db": self.MONGO_DB,
            "base_url": self.BASE_URL,
            "api_version": self.API_VERSION
        }


# 全局配置实例
config = Config()