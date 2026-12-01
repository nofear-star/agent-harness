from pathlib import Path

from harness.core.config import WORKDIR


def safe_path(p: str) -> Path:
    path = (WORKDIR / p).resolve()
    if not path.is_relative_to(WORKDIR):
        raise ValueError(f"Path escapes workspace: {p}")
    return path


def read_file(path: str, limit: int | None = None) -> str:
    lines = safe_path(path).read_text(encoding="utf-8").splitlines()
    if limit and limit < len(lines):
        lines = lines[:limit] + [f"... ({len(lines) - limit} more lines)"]
    return "\n".join(lines)


def write_file(path: str, content: str) -> str:
    fp = safe_path(path)
    fp.parent.mkdir(parents=True, exist_ok=True)
    fp.write_text(content, encoding="utf-8")
    return f"Wrote {len(content)} bytes to {path}"


def edit_file(path: str, old_text: str, new_text: str) -> str:
    fp = safe_path(path)
    text = fp.read_text(encoding="utf-8")
    if old_text not in text:
        return f"Error: text not found in {path}"
    fp.write_text(text.replace(old_text, new_text, 1), encoding="utf-8")
    return f"Edited {path}"
