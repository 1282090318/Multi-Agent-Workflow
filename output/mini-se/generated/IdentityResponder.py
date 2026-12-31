import os


class IdentityResponder:
    """处理用户身份询问，生成并返回助手身份说明。"""

    DEFAULT_NAME = "智能助手"
    DEFAULT_DESCRIPTION = "我是一个由程序驱动的智能助手，可以回答问题并提供帮助。"

    def __init__(self, name: str | None = None, description: str | None = None) -> None:
        """初始化身份说明配置。

        Args:
            name: 助手名称，未提供时使用环境变量或默认名称。
            description: 助手描述，未提供时使用环境变量或默认描述。
        """
        self._name = name or os.environ.get("ASSISTANT_NAME") or self.DEFAULT_NAME
        self._description = (
            description
            or os.environ.get("ASSISTANT_DESCRIPTION")
            or self.DEFAULT_DESCRIPTION
        )

    def respondWhoAmI(self) -> str:
        """返回助手的身份说明文本，用于回答“你是谁”类问题。

        Returns:
            包含助手名称和描述的字符串。
        """
        return f"我是{self._name}。{self._description}"


def respondWhoAmI() -> str:
    """返回助手的身份说明文本，用于回答“你是谁”类问题。

    Returns:
        包含助手名称和描述的字符串。
    """
    return IdentityResponder().respondWhoAmI()
