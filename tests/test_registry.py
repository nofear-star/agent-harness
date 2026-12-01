from types import SimpleNamespace

from harness.tools.base import Tool
from harness.tools.registry import ToolRegistry


def test_unknown_tool_returns_error():
    registry = ToolRegistry()
    block = SimpleNamespace(name="nope", input={})
    assert "unknown" in registry.dispatch(block)


def test_dispatch_calls_handler():
    registry = ToolRegistry()
    registry.register(Tool(
        "echo", "echo back", {"type": "object"},
        lambda text: f"got {text}",
    ))
    block = SimpleNamespace(name="echo", input={"text": "hi"})
    assert registry.dispatch(block) == "got hi"


def test_handler_exception_is_caught():
    registry = ToolRegistry()

    def boom():
        raise ValueError("bad")

    registry.register(Tool("boom", "boom", {"type": "object"}, boom))
    block = SimpleNamespace(name="boom", input={})
    assert "Error" in registry.dispatch(block)
