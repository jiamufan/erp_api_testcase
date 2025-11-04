import time
import datetime
import random
from typing import Any, Union, List


class TimeUtils:
    """时间工具类"""

    @staticmethod
    def get_current_time() -> str:
        return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    @staticmethod
    def get_timestamp() -> int:
        return int(time.time())

    @staticmethod
    def get_timestamp_ms() -> int:
        return int(time.time() * 1000)

    @staticmethod
    def add_days(days: int, base_time: Union[str, datetime.datetime] = None) -> str:
        if base_time is None:
            base_dt = datetime.datetime.now()
        elif isinstance(base_time, str):
            base_dt = datetime.datetime.strptime(base_time, "%Y-%m-%d %H:%M:%S")
        else:
            base_dt = base_time

        result_dt = base_dt + datetime.timedelta(days=days)
        return result_dt.strftime("%Y-%m-%d %H:%M:%S")

    @staticmethod
    def add_hours(hours: int, base_time: Union[str, datetime.datetime] = None) -> str:
        if base_time is None:
            base_dt = datetime.datetime.now()
        elif isinstance(base_time, str):
            base_dt = datetime.datetime.strptime(base_time, "%Y-%m-%d %H:%M:%S")
        else:
            base_dt = base_time

        result_dt = base_dt + datetime.timedelta(hours=hours)
        return result_dt.strftime("%Y-%m-%d %H:%M:%S")

    @staticmethod
    def add_minutes(minutes: int, base_time: Union[str, datetime.datetime] = None) -> str:
        if base_time is None:
            base_dt = datetime.datetime.now()
        elif isinstance(base_time, str):
            base_dt = datetime.datetime.strptime(base_time, "%Y-%m-%d %H:%M:%S")
        else:
            base_dt = base_time

        result_dt = base_dt + datetime.timedelta(minutes=minutes)
        return result_dt.strftime("%Y-%m-%d %H:%M:%S")

    @staticmethod
    def format_time(dt: datetime.datetime, fmt: str = "%Y-%m-%d %H:%M:%S") -> str:
        return dt.strftime(fmt)

    @staticmethod
    def parse_time(time_str: str, fmt: str = "%Y-%m-%d %H:%M:%S") -> datetime.datetime:
        return datetime.datetime.strptime(time_str, fmt)


class RandomUtils:
    """随机工具类"""

    @staticmethod
    def random_number(min_val: int = 0, max_val: int = 100) -> int:
        return random.randint(min_val, max_val)

    @staticmethod
    def random_choice(seq: List[Any]) -> Any:
        return random.choice(seq)

    @staticmethod
    def random_float(min_val: float = 0.0, max_val: float = 1.0, precision: int = 2) -> float:
        result = random.uniform(min_val, max_val)
        return round(result, precision)

    @staticmethod
    def random_sample(seq: List[Any], k: int = 1) -> List[Any]:
        return random.sample(seq, k)

    @staticmethod
    def random_date(start_date: str = "2020-01-01", end_date: str = "2023-12-31") -> str:
        start = datetime.datetime.strptime(start_date, "%Y-%m-%d")
        end = datetime.datetime.strptime(end_date, "%Y-%m-%d")

        delta = end - start
        random_days = random.randint(0, delta.days)

        random_date = start + datetime.timedelta(days=random_days)
        return random_date.strftime("%Y-%m-%d")

    @staticmethod
    def random_ipv4() -> str:
        return ".".join(str(random.randint(0, 255)) for _ in range(4))


# 创建全局实例
time_utils = TimeUtils()
random_utils = RandomUtils()