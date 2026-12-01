import json
import uuid
from pathlib import Path

from harness.core.config import TRAJECTORY_DIR


class TrajectoryLogger:
    """块级轨迹日志：任务结束可回放，是课题误剪/冗余标注的原始数据。"""

    def __init__(self):
        TRAJECTORY_DIR.mkdir(parents=True, exist_ok=True)
        self.path = TRAJECTORY_DIR / f"traj_{uuid.uuid4().hex[:8]}.jsonl"
        self.records: list[dict] = []

    def log(self, event: str, **data) -> None:
        record = {"event": event, **data}
        self.records.append(record)
        with self.path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(record, ensure_ascii=False, default=str) + "\n")
