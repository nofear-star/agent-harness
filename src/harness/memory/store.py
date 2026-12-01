import json
import uuid
from pathlib import Path

from harness.core.config import WORKDIR


class MemoryStore:
    """文件持久化的记忆条目；任务结束后才允许写入。"""

    def __init__(self, path: Path | None = None):
        self.path = Path(path or (WORKDIR / "memory.jsonl"))
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def add(self, fact: str, kind: str = "lesson", source: str = "") -> str:
        entry = {
            "id": uuid.uuid4().hex[:8],
            "fact": fact,
            "kind": kind,
            "source": source,
        }
        with self.path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(entry, ensure_ascii=False) + "\n")
        return entry["id"]

    def all(self) -> list[dict]:
        if not self.path.exists():
            return []
        return [
            json.loads(line)
            for line in self.path.read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
