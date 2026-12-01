def spawn_subagent(harness, description: str, prompt: str) -> str:
    """子代理：全新消息列表，只回传最终文本；中间过程不进主代理上下文。"""
    messages = [{"role": "user", "content": f"Task: {description}\n\n{prompt}"}]
    return harness.run_messages(
        messages,
        tools=harness.readonly_tools(),
        label="subagent",
    )
