"""
ERP API自动化测试项目
"""

__version__ = '1.0.0'
__author__ = 'ERP Test Team'

# 设置Python路径
import sys
import os

# 将项目根目录添加到Python路径
project_root = os.path.dirname(os.path.abspath(__file__))
if project_root not in sys.path:
    sys.path.insert(0, project_root)