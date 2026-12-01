from dataclasses import dataclass, field
import uuid


@dataclass
class Block:
    id: str = field(default_factory=lambda: uuid.uuid4().hex[:8])
    role: str = ""            # user / assistant / tool_result
    kind: str = ""            # task / tool_call / tool_result / summary / memory / skill
    text: str = ""
    source: str = ""          # 哪个工具 / 哪一步产生
    referenced: int = 0       # 后续被引用次数
    archived: bool = False
