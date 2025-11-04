#!/usr/bin/env python3
import os
import sys


def check_project_structure():
    """检查项目结构"""
    print("📁 检查项目结构...")

    required_dirs = [
        'config',
        'utils',
        'core',
        'api',
        'tests',
        'tests/oms',
        'tests/wdc',
        'tests/ims',
        'tests/fin',
        'reports',
        'reports/allure-results',
        'reports/logs'
    ]

    required_files = [
        'config/__init__.py',
        'config/config.py',
        'config/environments.py',
        'config/test_data.py',
        'utils/__init__.py',
        'utils/core_utils.py',
        'utils/data_utils.py',
        'utils/api_utils.py',
        'utils/mongo_utils.py',
        'utils/allure_utils.py',
        'core/__init__.py',
        'core/base_api.py',
        'core/base_test.py',
        'core/logger.py',
        'api/__init__.py',
        'api/auth_api.py',
        'api/oms_api.py',
        'api/wdc_api.py',
        'api/ims_api.py',
        'api/fin_api.py',
        'tests/__init__.py',
        'tests/conftest.py',
        'tests/test_auth.py',
        'tests/test_simple.py',
        'requirements.txt',
        '.env.example',
        'pytest.ini',
        'run_tests.py'
    ]

    all_good = True

    for dir_path in required_dirs:
        if os.path.exists(dir_path) and os.path.isdir(dir_path):
            print(f"✅ 目录存在: {dir_path}")
        else:
            print(f"❌ 目录缺失: {dir_path}")
            all_good = False

    for file_path in required_files:
        if os.path.exists(file_path) and os.path.isfile(file_path):
            print(f"✅ 文件存在: {file_path}")
        else:
            print(f"❌ 文件缺失: {file_path}")
            all_good = False

    return all_good


def check_python_environment():
    """检查Python环境"""
    print("\n🐍 检查Python环境...")

    try:
        import pytest
        print("✅ pytest 已安装")
    except ImportError:
        print("❌ pytest 未安装")
        return False

    try:
        import requests
        print("✅ requests 已安装")
    except ImportError:
        print("❌ requests 未安装")
        return False

    try:
        import pymongo
        print("✅ pymongo 已安装")
    except ImportError:
        print("❌ pymongo 未安装")
        return False

    try:
        import allure
        print("✅ allure-pytest 已安装")
    except ImportError:
        print("❌ allure-pytest 未安装")
        return False

    return True


if __name__ == '__main__':
    print("🔍 ERP API测试项目健康检查...")

    structure_ok = check_project_structure()
    environment_ok = check_python_environment()

    if structure_ok and environment_ok:
        print("\n🎉 项目健康检查通过！")
        print("📝 下一步：运行 'python test_import_fixed.py' 测试导入")
        sys.exit(0)
    else:
        print("\n💥 项目健康检查失败！")
        sys.exit(1)