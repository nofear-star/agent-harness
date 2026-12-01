DENY_PATTERNS = ["rm -rf /", "sudo", "shutdown", "reboot", "> /dev/"]
ASK_TOOLS = {"write_file", "edit_file", "bash"}


def check_rules(tool_name: str, args: dict) -> tuple[str, str]:
    """返回 (decision, reason)：decision ∈ deny / ask / allow。"""
    if tool_name == "bash":
        cmd = args.get("command", "")
        for pattern in DENY_PATTERNS:
            if pattern in cmd:
                return "deny", f"blocked pattern: {pattern}"
        return "ask", "shell command may modify the workspace"
    if tool_name in ASK_TOOLS:
        return "ask", f"{tool_name} writes or modifies files"
    return "allow", "read-only operation"
