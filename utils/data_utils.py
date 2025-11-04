import json
import random
import string
import hashlib
import re
from typing import Any, Union, List, Dict, Optional


class DataUtils:
    """数据工具类"""

    @staticmethod
    def generate_random_string(length: int = 10) -> str:
        """生成随机字符串"""
        return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

    @staticmethod
    def generate_random_number(min_val: int = 0, max_val: int = 100) -> int:
        """生成随机数字"""
        return random.randint(min_val, max_val)

    @staticmethod
    def generate_random_email() -> str:
        """生成随机邮箱地址"""
        domains = ["gmail.com", "yahoo.com", "hotmail.com", "outlook.com", "example.com"]
        username = DataUtils.generate_random_string(8).lower()
        domain = random.choice(domains)
        return f"{username}@{domain}"

    @staticmethod
    def generate_random_phone() -> str:
        """生成随机手机号"""
        prefixes = ["130", "131", "132", "133", "134", "135", "136", "137", "138", "139",
                    "150", "151", "152", "153", "155", "156", "157", "158", "159",
                    "180", "181", "182", "183", "184", "185", "186", "187", "188", "189"]
        prefix = random.choice(prefixes)
        suffix = ''.join([str(random.randint(0, 9)) for _ in range(8)])
        return f"{prefix}{suffix}"

    @staticmethod
    def generate_random_chinese_string(length: int = 5) -> str:
        """生成随机中文字符串"""
        chinese_chars = [chr(random.randint(0x4e00, 0x9fff)) for _ in range(length)]
        return ''.join(chinese_chars)

    @staticmethod
    def safe_json_dumps(obj: Any, ensure_ascii: bool = False, **kwargs) -> str:
        """安全的JSON序列化"""

        def default_serializer(obj):
            try:
                return str(obj)
            except:
                return f"<non-serializable: {type(obj).__name__}>"

        return json.dumps(obj, ensure_ascii=ensure_ascii, default=default_serializer, **kwargs)

    @staticmethod
    def safe_json_loads(json_str: str, default: Any = None) -> Any:
        """安全的JSON反序列化"""
        try:
            return json.loads(json_str)
        except (json.JSONDecodeError, TypeError):
            return default

    @staticmethod
    def md5_encrypt(text: str) -> str:
        """MD5加密"""
        return hashlib.md5(text.encode()).hexdigest()

    @staticmethod
    def is_valid_email(email: str) -> bool:
        """验证邮箱格式"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None

    @staticmethod
    def is_valid_phone(phone: str) -> bool:
        """验证手机号格式"""
        pattern = r'^1[3-9]\d{9}$'
        return re.match(pattern, phone) is not None

    @staticmethod
    def dict_to_str(data: Dict, separator: str = "; ") -> str:
        """字典转字符串"""
        return separator.join(f"{k}: {v}" for k, v in data.items())

    @staticmethod
    def str_to_dict(text: str, separator: str = "; ") -> Dict:
        """字符串转字典"""
        result = {}
        pairs = text.split(separator)
        for pair in pairs:
            if ":" in pair:
                key, value = pair.split(":", 1)
                result[key.strip()] = value.strip()
        return result


# 创建全局实例

data_utils = DataUtils()