import os
import sys

# 添加项目根目录到Python路径
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from core.base_api import BaseAPI
from typing import Dict, Any


class AuthAPI(BaseAPI):
    """认证相关API"""

    def __init__(self):
        # 延迟导入，避免循环依赖
        from utils.api_utils import ApiUtils
        from utils.data_utils import data_utils

        super().__init__()  # 先调用父类初始化
        self.data_utils = data_utils
        self.endpoint = "auth"

    def login(self, username: str, password: str) -> Dict[str, Any]:
        """用户登录"""
        login_data = {
            "username": username,
            "password": self.data_utils.md5_encrypt(password)
        }
        response = self.api_utils.post(f"{self.endpoint}/login", json_data=login_data)

        if response.get("status_code") == 200:
            token = response.get("data", {}).get("token")
            if token:
                self.api_utils.set_token(token)

        return response

    def logout(self) -> Dict[str, Any]:
        """用户登出"""
        response = self.api_utils.post(f"{self.endpoint}/logout")
        self.api_utils.set_token("")
        return response

    def get_user_info(self) -> Dict[str, Any]:
        """获取用户信息"""
        return self.api_utils.get(f"{self.endpoint}/userinfo")


# 确保只导出类，不创建全局实例
__all__ = ['AuthAPI']