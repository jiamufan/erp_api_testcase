#!/usr/bin/env python3
import os
import sys
import pytest
import argparse
import subprocess

# 添加项目根目录到Python路径
project_root = os.path.dirname(os.path.abspath(__file__))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from core.logger import logger_instance as logger
from config.config import config


def setup_environment():
    """设置测试环境"""
    # 创建报告目录
    os.makedirs('reports/allure-results', exist_ok=True)
    os.makedirs('reports/logs', exist_ok=True)
    os.makedirs('reports/html', exist_ok=True)
    # 设置环境变量
    os.environ['PYTHONIOENCODING'] = 'utf-8'

def parse_arguments():
    """解析命令行参数"""
    parser = argparse.ArgumentParser(description='ERP接口自动化测试')
    parser.add_argument('--env', choices=['test', 'pre', 'prod'],
                        default='test', help='测试环境 (默认: test)')
    parser.add_argument('--module', choices=['oms', 'wdc', 'ims', 'fin', 'auth', 'all'],
                        default='all', help='测试模块 (默认: all)')
    parser.add_argument('--mark', help='pytest mark表达式')
    parser.add_argument('--allure', action='store_true', help='生成Allure报告')
    parser.add_argument('--html', action='store_true', help='生成HTML报告')
    parser.add_argument('--parallel', type=int, default=1, help='并行执行数量')
    parser.add_argument('--test-file', help='运行指定测试文件')
    parser.add_argument('--allure-report', action='store_true', help='生成并打开Allure报告')
    parser.add_argument('--reruns', type=int, default=0, help='失败重试次数')
    parser.add_argument('--timeout', type=int, default=30, help='测试超时时间(秒)')
    return parser.parse_args()


def get_test_paths(module):
    """根据模块获取测试路径"""
    module_map = {
        'oms': 'tests/oms',
        'wdc': 'tests/wdc',
        'ims': 'tests/ims',
        'fin': 'tests/fin',
        'auth': 'tests/test_auth.py',
        'all': 'tests'
    }
    return module_map.get(module, 'tests')


def run_tests(args):
    """运行测试"""
    logger.info(f"开始执行ERP接口自动化测试 - 环境: {args.env}, 模块: {args.module}")

    # 设置环境
    config.switch_environment(args.env)
    env_info = config.get_environment_info()
    logger.info(f"环境信息: {env_info}")

    # 构建pytest参数
    pytest_args = []

    if args.test_file:
        pytest_args.append(args.test_file)
    else:
        pytest_args.append(get_test_paths(args.module))

    pytest_args.extend([
        '-v',
        '--log-level=INFO',
        '--alluredir=reports/allure-results',
        '--clean-alluredir'
    ])

    if args.mark:
        pytest_args.extend(['-m', args.mark])

    if args.parallel > 1:
        pytest_args.extend(['-n', str(args.parallel)])

    if args.reruns > 0:
        pytest_args.extend(['--reruns', str(args.reruns)])

    if args.timeout > 0:
        pytest_args.extend(['--timeout', str(args.timeout)])

    if args.html:
        pytest_args.extend([
            '--html=reports/html/report.html',
            '--self-contained-html'
        ])

    # 执行测试
    logger.info(f"执行命令: pytest {' '.join(pytest_args)}")
    exit_code = pytest.main(pytest_args)

    # 生成Allure报告
    if args.allure or args.allure_report:
        generate_allure_report()

    # 打开Allure报告
    if args.allure_report:
        open_allure_report()

    return exit_code == 0


def generate_allure_report():
    """生成Allure报告"""
    try:
        cmd = ['allure', 'generate', 'reports/allure-results', '-o', 'reports/allure-report', '--clean']
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        logger.info("Allure报告生成成功")
        logger.info(f"报告路径: {os.path.abspath('reports/allure-report/index.html')}")
    except subprocess.CalledProcessError as e:
        logger.error(f"Allure报告生成失败: {e}")
    except FileNotFoundError:
        logger.error("Allure未安装，请先安装Allure: https://docs.qameta.io/allure/")


def open_allure_report():
    """打开Allure报告"""
    try:
        cmd = ['allure', 'open', 'reports/allure-report']
        subprocess.Popen(cmd)
        logger.info("Allure报告已打开")
    except FileNotFoundError:
        logger.error("Allure未安装，无法打开报告")


if __name__ == '__main__':
    # 设置环境
    setup_environment()

    # 解析参数
    args = parse_arguments()

    # 运行测试
    success = run_tests(args)

    if success:
        logger.info("所有测试执行成功！")
        sys.exit(0)
    else:
        logger.error("部分测试执行失败！")
        sys.exit(1)