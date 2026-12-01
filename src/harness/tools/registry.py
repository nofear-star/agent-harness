from harness.tools.base import Tool


class ToolRegistry:
    """工具注册表：新增工具只 register，不改主循环。"""

    def __init__(self):
        self._tools: dict[str, Tool] = {}

    def register(self, tool: Tool) -> None:
        self._tools[tool.name] = tool

    def schemas(self) -> list[dict]:
        return [
            {
                "name": t.name,
                "description": t.description,
                "input_schema": t.input_schema,
            }
            for t in self._tools.values()
        ]

    def dispatch(self, block, permission_check=None) -> str:
        tool = self._tools.get(block.name)
        if tool is None:
            return f"Error: unknown tool {block.name}"
        if permission_check is not None and not permission_check(block):
            return "Permission denied."
        try:
            return str(tool.handler(**block.input))
        except Exception as e:
            return f"Error: {e}"
