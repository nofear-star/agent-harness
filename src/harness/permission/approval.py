from harness.permission.rules import check_rules


def ask_user(tool_name: str, args: dict, reason: str) -> bool:
    print(f"\n[permission] {reason}\n   Tool: {tool_name}({args})")
    return input("   Allow? [y/N] ").strip().lower() in ("y", "yes")


def make_permission_check(approver=ask_user):
    """构造一个 permission_check(block) -> bool。approver 可注入便于测试。"""

    def check(block) -> bool:
        decision, reason = check_rules(block.name, dict(block.input))
        if decision == "deny":
            print(f"[blocked] {reason}")
            return False
        if decision == "ask":
            return approver(block.name, dict(block.input), reason)
        return True

    return check
