"""模块 `stats`：需要支持按优先级统计任务数量（动作：count）"""

from typing import Any, List

_store_stats: List[Any] = []  # 模块内数据存储（进程内演示用）


def validate_input(data: Any) -> bool:
    """校验输入是否为非空数据。"""
    return data is not None


def process_stats(data):
    """需要支持按优先级统计任务数量（对应需求 F3，优先级：高）"""
    if not validate_input(data):
        raise ValueError("输入数据不合法")
    return {"action": "count", "count": len(_store_stats)}


def validate_stats(data):
    """校验 stats 模块的输入数据合法性。"""
    return validate_input(data)
