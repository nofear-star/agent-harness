from harness.core.adapter import call_model
from harness.core.config import MAX_TURNS


def _final_text(content) -> str:
    out = []
    for block in content:
        if getattr(block, "type", None) == "text":
            out.append(block.text)
    return "\n".join(out)


def run_loop(messages: list, model: str, system: str, tools: list,
             dispatch, max_turns: int = MAX_TURNS, tracer=None) -> str:
    """主循环：调模型 -> 解析工具调用 -> 执行 -> 结果回灌，直到模型不再调工具。

    dispatch(block) -> str：由注册表 + 权限管线提供，循环主干不写工具判断。
    """
    for turn in range(max_turns):
        response = call_model(model, system, messages, tools)
        messages.append({"role": "assistant", "content": response.content})

        tool_calls = [
            b for b in response.content if getattr(b, "type", None) == "tool_use"
        ]
        if tracer:
            tracer.log("turn", turn=turn, tool_calls=[b.name for b in tool_calls])

        if not tool_calls:
            return _final_text(response.content)

        results = []
        for block in tool_calls:
            output = dispatch(block)
            if tracer:
                tracer.log("tool", turn=turn, tool=block.name,
                           args=block.input, output=output)
            results.append({
                "type": "tool_result",
                "tool_use_id": block.id,
                "content": output,
            })
        messages.append({"role": "user", "content": results})

    return "(max turns reached; control returned to user)"
