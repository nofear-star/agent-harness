from pathlib import Path


class SkillLoader:
    """技能目录：启动时只暴露清单，需要时再 load 全文。"""

    def __init__(self, library_dir: Path):
        self.dir = Path(library_dir)

    def manifest(self) -> list[dict]:
        out: list[dict] = []
        if not self.dir.exists():
            return out
        for skill_dir in sorted(self.dir.iterdir()):
            md = skill_dir / "SKILL.md"
            if md.exists():
                lines = md.read_text(encoding="utf-8").splitlines()
                desc = next(
                    (l.lstrip("# ").strip() for l in lines if l.strip()),
                    skill_dir.name,
                )
                out.append({"name": skill_dir.name, "description": desc})
        return out

    def load(self, name: str) -> str:
        md = self.dir / name / "SKILL.md"
        if not md.exists():
            return f"Error: skill {name} not found"
        return md.read_text(encoding="utf-8")
