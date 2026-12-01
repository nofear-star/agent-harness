import json
from pathlib import Path

from harness.context.policy import ContextPolicy
from harness.core.config import ARCHIVE_DIR, CONTEXT_CHAR_LIMIT


class ContextManager:
    """上下文处置：截大输出 -> 整对驱逐 -> 摘要回填 -> 无损归档。

    第一版以无损归档为主；摘要回填在课题阶段接入模型调用。
    """

    KEEP_RECENT_RESULTS = 3

    def __init__(self, policy: ContextPolicy | None = None,
                 archive_dir: Path = ARCHIVE_DIR):
        self.policy = policy or ContextPolicy()
        self.archive_dir = Path(archive_dir)
        self.archive_dir.mkdir(parents=True, exist_ok=True)
        self._archive: dict[str, str] = {}

    @staticmethod
    def estimate_chars(messages: list) -> int:
        return len(json.dumps(messages, default=str, ensure_ascii=False))

    @staticmethod
    def _is_tool_result_msg(message: dict) -> bool:
        content = message.get("content")
        return (
            message.get("role") == "user"
            and isinstance(content, list)
            and any(
                isinstance(b, dict) and b.get("type") == "tool_result"
                for b in content
            )
        )

    def maybe_compact(self, messages: list,
                      limit: int = CONTEXT_CHAR_LIMIT) -> None:
        if self.estimate_chars(messages) <= limit:
            return
        self._archive_old_pairs(messages, self.KEEP_RECENT_RESULTS)

    def _archive_old_pairs(self, messages: list, keep_recent: int) -> None:
        result_idx = [
            i for i, m in enumerate(messages) if self._is_tool_result_msg(m)
        ]
        stale = result_idx[:-keep_recent] if len(result_idx) > keep_recent else []
        for i in stale:
            message = messages[i]
            for block in message["content"]:
                if not (isinstance(block, dict)
                        and block.get("type") == "tool_result"):
                    continue
                text = block.get("content", "")
                if not isinstance(text, str) or len(text) <= 1000:
                    continue
                aid = f"blk_{len(self._archive)}"
                self._archive[aid] = text
                preview = text[:200].replace("\n", " ")
                block["content"] = f"[archived {aid}; preview: {preview}...]"

    def restore(self, aid: str) -> str:
        return self._archive.get(aid, "Error: archived block not found")
