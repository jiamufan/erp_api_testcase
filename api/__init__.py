"""
API接口封装模块
"""

# 不再导入全局实例，改为导入类
from .auth_api import AuthAPI
from .oms_api import OMSAPI
from .wdc_api import WDCAPI
from .ims_api import IMSAPI
from .fin_api import FINAPI

__all__ = [
    'AuthAPI',
    'OMSAPI',
    'WDCAPI',
    'IMSAPI',
    'FINAPI'
]