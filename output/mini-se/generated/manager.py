"""模块 `manager`：开发一个个人任务管理小工具（动作：echo）"""

from typing import Any, List

_store_manager: List[Any] = []  # 模块内数据存储（进程内演示用）


def validate_input(data: Any) -> bool:
    """校验输入是否为非空数据。"""
    return data is not None


def process_manager(data):
    """开发一个个人任务管理小工具（对应需求 F1，优先级：中）"""
    if not validate_input(data):
        raise ValueError("输入数据不合法")
    return data


def validate_manager(data):
    """校验 manager 模块的输入数据合法性。"""
    return validate_input(data)
