"""模块 `task`：必须支持任务的创建、删除和查询（动作：create/delete/query）"""

from typing import Any, List

_store_task: List[Any] = []  # 模块内数据存储（进程内演示用）


def validate_input(data: Any) -> bool:
    """校验输入是否为非空数据。"""
    return data is not None


def process_task(data):
    """必须支持任务的创建、删除和查询（对应需求 F2，优先级：高）"""
    if not validate_input(data):
        raise ValueError("输入数据不合法")
    action = data.get("action", "create") if isinstance(data, dict) else "create"
    if action == "create":
        _store_task.append(data)
        return {"action": "create", "count": len(_store_task)}
    if action == "delete":
        key = data.get("id") if isinstance(data, dict) else data
        before = len(_store_task)
        _store_task[:] = [x for x in _store_task if (x.get("id") if isinstance(x, dict) else x) != key]
        return {"action": "delete", "removed": before - len(_store_task)}
    if action == "query":
        return {"action": "query", "items": list(_store_task)}
    return data


def validate_task(data):
    """校验 task 模块的输入数据合法性。"""
    return validate_input(data)
