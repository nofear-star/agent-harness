"""模型接入层。换模型提供商时只改这个文件。

anthropic SDK 在真正调用时才导入，未装 SDK 也能跑注册表/权限/上下文等单测。
"""
import os

_client = None


def _get_client():
    global _client
    if _client is None:
        from anthropic import Anthropic

        if os.getenv("ANTHROPIC_BASE_URL"):
            os.environ.pop("ANTHROPIC_AUTH_TOKEN", None)
        _client = Anthropic(base_url=os.getenv("ANTHROPIC_BASE_URL"))
    return _client


def call_model(model: str, system: str, messages: list, tools: list,
               max_tokens: int = 8000):
    return _get_client().messages.create(
        model=model,
        system=system,
        messages=messages,
        tools=tools,
        max_tokens=max_tokens,
    )
