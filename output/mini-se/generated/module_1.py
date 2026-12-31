"""模块 `module_1`：你是谁（动作：echo）"""

from typing import Any, List

_store_module_1: List[Any] = []  # 模块内数据存储（进程内演示用）


def validate_input(data: Any) -> bool:
    """校验输入是否为非空数据。"""
    return data is not None


def process_module_1(data):
    """你是谁（对应需求 F1，优先级：中）"""
    if not validate_input(data):
        raise ValueError("输入数据不合法")
    return data


def validate_module_1(data):
    """校验 module_1 模块的输入数据合法性。"""
    return validate_input(data)
