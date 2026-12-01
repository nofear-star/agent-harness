import glob as g

from harness.core.config import WORKDIR


def glob(pattern: str) -> str:
    matches = sorted({
        m for m in g.glob(pattern, root_dir=WORKDIR, recursive=True)
        if (WORKDIR / m).resolve().is_relative_to(WORKDIR)
    })
    shown = matches[:200]
    if len(matches) > 200:
        shown.append("... (more matches omitted; narrow the pattern)")
    return "\n".join(shown) if shown else "(no matches)"
