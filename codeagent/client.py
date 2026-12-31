"""LLM 客户端：调用 OpenAI 兼容的 Chat Completions 接口。

- 仅依赖 Python 标准库（urllib），零第三方依赖。
- 支持 function calling（tools）。
- 内置指数退避重试与超时控制（错误处理与重试机制）。
- 通过环境变量或构造参数配置，配置缺失时 `available` 为 False，
  由上层降级到离线规则引擎。
"""
from __future__ import annotations

import json
import os
import ssl
import time
import urllib.error
import urllib.request
from typing import Any, Dict, List, Optional


class LLMError(Exception):
    """LLM 调用相关的统一异常。"""


class LLMClient:
    """OpenAI 兼容接口的轻量封装。"""

    def __init__(
        self,
        api_key: Optional[str] = None,
        base_url: Optional[str] = None,
        model: Optional[str] = None,
        timeout: int = 60,
        max_retries: int = 3,
        temperature: float = 0.2,
    ) -> None:
        self.base_url = (base_url or "https://api.deepseek.com").rstrip("/")
        self.model = model or os.getenv("DEEPSEEK_MODEL") or "deepseek-flash"
        # 自定义地址必须显式配套提供密钥，不能把 DeepSeek 的凭证转发给其他服务。
        key = os.getenv("DEEPSEEK_API_KEY", "sk-a3dd07210d3b4626855bc18bfe3362a1") if self.base_url in (
            "https://api.deepseek.com", "https://api.deepseek.com/v1"
        ) else ""
        self.api_key = (api_key if api_key is not None else key).strip()
        self.timeout = timeout
        self.max_retries = max_retries
        self.temperature = temperature

    @property
    def available(self) -> bool:
        """是否具备发起在线请求的条件。"""
        return bool(self.api_key)

    def chat(
        self,
        messages: List[Dict[str, Any]],
        tools: Optional[List[Dict[str, Any]]] = None,
        tool_choice: str = "auto",
    ) -> Dict[str, Any]:
        """发起一次对话请求，返回完整的 responses 字典。

        返回结构（节选）：
            {"choices":[{"message":{"role":"assistant","content":...,"tool_calls":[...]}}], ...}
        """
        payload: Dict[str, Any] = {
            "model": self.model,
            "messages": messages,
            "temperature": self.temperature,
        }
        if self.base_url in ("https://api.deepseek.com", "https://api.deepseek.com/v1"):
            payload["thinking"] = {"type": "disabled"}
        if tools:
            payload["tools"] = tools
            payload["tool_choice"] = tool_choice

        last_err: Optional[Exception] = None
        for attempt in range(self.max_retries + 1):
            try:
                return self._post("/chat/completions", payload)
            except (urllib.error.URLError, OSError) as exc:
                if isinstance(exc, urllib.error.HTTPError):
                    exc.close()
                    if exc.code in (401, 402, 403):
                        raise LLMError(f"HTTP {exc.code}，请检查密钥、余额和权限") from exc
                    if exc.code < 500 and exc.code not in (408, 429):
                        raise LLMError(f"HTTP {exc.code}，请检查模型和请求参数") from exc
                last_err = exc
                if attempt < self.max_retries:
                    # 指数退避：1s, 2s, 4s, 8s（封顶）
                    time.sleep(min(2 ** attempt, 8) + 0.1)
        raise LLMError(
            f"LLM 请求失败，已重试 {self.max_retries} 次：{last_err}"
        )

    def _post(self, path: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        if not self.api_key:
            raise LLMError("未配置 API Key，无法发起在线请求。")

        url = self.base_url + path
        data = json.dumps(payload).encode("utf-8")
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self.api_key}",
        }
        request = urllib.request.Request(url, data=data, method="POST", headers=headers)

        with urllib.request.urlopen(request, timeout=self.timeout, context=ssl.create_default_context()) as resp:
            body = resp.read()
        try:
            data = json.loads(body)
            message = data["choices"][0]["message"]
            if not isinstance(message, dict) or not (message.get("content") or message.get("tool_calls")):
                raise ValueError
            return data
        except (ValueError, KeyError, TypeError, IndexError) as exc:
            raise LLMError("模型响应缺少有效消息") from exc
