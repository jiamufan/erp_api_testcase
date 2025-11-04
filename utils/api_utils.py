import requests
import json
from typing import Dict, Any, Optional
import os
import sys

# 添加项目根目录到Python路径
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.insert(0, project_root)


class ApiUtils:
    """API工具类 - 不再使用全局实例"""

    def __init__(self):
        from config.config import config
        from core.logger import logger_instance

        self.session = requests.Session()
        self.base_url = config.BASE_URL
        self.timeout = config.TEST_TIMEOUT
        self.token = None
        self.logger = logger_instance
        self.config = config

    def set_token(self, token: str):
        """设置认证token"""
        self.token = token
        self.session.headers.update({"Authorization": f"Bearer {token}"})

    def _handle_response(self, response: requests.Response) -> Dict[str, Any]:
        """处理响应"""
        try:
            response_data = response.json()
        except json.JSONDecodeError:
            response_data = {"text": response.text}

        self.logger.info(f"响应状态码: {response.status_code}")
        self.logger.debug(f"响应数据: {response_data}")

        return {
            "status_code": response.status_code,
            "data": response_data,
            "headers": dict(response.headers)
        }

    def get(self, endpoint: str, params: Dict = None, **kwargs) -> Dict[str, Any]:
        """GET请求"""
        url = self.config.get_api_url(endpoint)
        self.logger.info(f"GET请求: {url}")
        self.logger.info(f"请求参数: {params}")

        response = self.session.get(
            url,
            params=params,
            timeout=self.timeout,
            **kwargs
        )
        return self._handle_response(response)

    def post(self, endpoint: str, data: Dict = None, json_data: Dict = None, **kwargs) -> Dict[str, Any]:
        """POST请求"""
        url = self.config.get_api_url(endpoint)
        self.logger.info(f"POST请求: {url}")
        self.logger.info(f"请求数据: {data or json_data}")

        response = self.session.post(
            url,
            data=data,
            json=json_data,
            timeout=self.timeout,
            **kwargs
        )
        return self._handle_response(response)

    def put(self, endpoint: str, data: Dict = None, json_data: Dict = None, **kwargs) -> Dict[str, Any]:
        """PUT请求"""
        url = self.config.get_api_url(endpoint)
        self.logger.info(f"PUT请求: {url}")
        self.logger.info(f"请求数据: {data or json_data}")

        response = self.session.put(
            url,
            data=data,
            json=json_data,
            timeout=self.timeout,
            **kwargs
        )
        return self._handle_response(response)

    def delete(self, endpoint: str, **kwargs) -> Dict[str, Any]:
        """DELETE请求"""
        url = self.config.get_api_url(endpoint)
        self.logger.info(f"DELETE请求: {url}")

        response = self.session.delete(
            url,
            timeout=self.timeout,
            **kwargs
        )
        return self._handle_response(response)

# 不再创建全局实例，改为在需要的地方实例化