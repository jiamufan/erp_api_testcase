import logging
import os
from datetime import datetime


class Logger:
    """日志管理类"""

    def __init__(self):
        # 延迟导入配置，避免循环依赖
        from config.config import config

        self.logger = logging.getLogger('erp_autotest')
        self.logger.setLevel(logging.DEBUG)

        # 创建logs目录
        log_dir = os.path.join(config.REPORT_PATH, 'logs')
        os.makedirs(log_dir, exist_ok=True)

        # 文件处理器
        log_file = os.path.join(log_dir, f'test_{datetime.now().strftime("%Y%m%d_%H%M%S")}.log')
        file_handler = logging.FileHandler(log_file, encoding='utf-8')
        file_handler.setLevel(logging.DEBUG)

        # 控制台处理器
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)

        # 格式化器
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        file_handler.setFormatter(formatter)
        console_handler.setFormatter(formatter)

        # 添加处理器
        self.logger.addHandler(file_handler)
        self.logger.addHandler(console_handler)

    def debug(self, message):
        self.logger.debug(message)

    def info(self, message):
        self.logger.info(message)

    def warning(self, message):
        self.logger.warning(message)

    def error(self, message):
        self.logger.error(message)

    def critical(self, message):
        self.logger.critical(message)


# 创建全局日志实例
logger_instance = Logger()