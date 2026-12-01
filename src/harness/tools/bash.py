import subprocess

from harness.core.config import WORKDIR

DENY_PATTERNS = ["rm -rf /", "sudo", "shutdown", "reboot", "> /dev/"]


def run_bash(command: str, timeout: int = 120) -> str:
    if any(p in command for p in DENY_PATTERNS):
        return "Error: dangerous command blocked"
    try:
        r = subprocess.run(
            command, shell=True, cwd=WORKDIR,
            capture_output=True, text=True, errors="replace", timeout=timeout,
        )
        out = (r.stdout + r.stderr).strip()
        return out[:50000] if out else "(no output)"
    except subprocess.TimeoutExpired:
        return "Error: Timeout (120s)"
    except (FileNotFoundError, OSError) as e:
        return f"Error: {e}"
