"""模块 `task_2`：可选：支持任务提醒（动作：echo）"""

from typing import Any, List

_store_task_2: List[Any] = []  # 模块内数据存储（进程内演示用）


def validate_input(data: Any) -> bool:
    """校验输入是否为非空数据。"""
    return data is not None


def process_task_2(data):
    """可选：支持任务提醒（对应需求 F4，优先级：低）"""
    if not validate_input(data):
        raise ValueError("输入数据不合法")
    return data


def validate_task_2(data):
    """校验 task_2 模块的输入数据合法性。"""
    return validate_input(data)
