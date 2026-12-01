import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(override=True)

MODEL_ID = os.getenv("MODEL_ID", "claude-sonnet-4-5")
WORKDIR = Path(os.getenv("WORKDIR", "./workspace")).resolve()
WORKDIR.mkdir(parents=True, exist_ok=True)

MAX_TURNS = int(os.getenv("MAX_TURNS", "30"))
CONTEXT_CHAR_LIMIT = int(os.getenv("CONTEXT_CHAR_LIMIT", "50000"))

TRAJECTORY_DIR = WORKDIR / "trajectories"
ARCHIVE_DIR = WORKDIR / "archive"
POLICY_DIR = Path(os.getenv("POLICY_DIR", "./policy"))
