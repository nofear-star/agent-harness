class ContextPolicy:
    """可插拔的上下文处置策略。

    v1：固定启发式。
    课题阶段：从 policy/context_rules.jsonl 读取回写的规则条目；
    不训练参数，策略决策全部来自外部工件。
    """

    def decide(self, block, budget_state: dict) -> str:
        """返回 keep / summarize / archive / restore。"""
        if block.kind == "task":
            return "keep"
        if block.kind == "tool_result" and len(block.text) > 4000:
            return "archive"
        return "keep"
