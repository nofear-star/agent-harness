from harness.core.config import MODEL_ID, WORKDIR
from harness.core.loop import run_loop
from harness.memory.retrieve import retrieve
from harness.memory.store import MemoryStore
from harness.permission.approval import make_permission_check
from harness.context.manager import ContextManager
from harness.skills.loader import SkillLoader
from harness.todo import TodoStore
from harness.tools.base import Tool
from harness.tools.bash import run_bash
from harness.tools.file import edit_file, read_file, write_file
from harness.tools.registry import ToolRegistry
from harness.tools.search import glob
from harness.tracing.trajectory import TrajectoryLogger


class AgentHarness:
    """组装注册表、权限、计划、技能、上下文、记忆、轨迹埋点。"""

    def __init__(self, model: str = MODEL_ID, skills_dir=None, tracer=None):
        self.model = model
        self.registry = ToolRegistry()
        self.permission = make_permission_check()
        self.todo = TodoStore()
        self.skills = SkillLoader(skills_dir or (WORKDIR / "skills"))
        self.context = ContextManager()
        self.memory = MemoryStore()
        self.tracer = tracer or TrajectoryLogger()
        self._register()

    def _register(self) -> None:
        r = self.registry
        r.register(Tool(
            "bash", "Run a shell command in the workspace.",
            {"type": "object",
             "properties": {"command": {"type": "string"}},
             "required": ["command"]},
            run_bash,
        ))
        r.register(Tool(
            "read_file", "Read a file from the workspace.",
            {"type": "object",
             "properties": {"path": {"type": "string"},
                            "limit": {"type": "integer"}},
             "required": ["path"]},
            read_file,
        ))
        r.register(Tool(
            "write_file", "Write content to a file in the workspace.",
            {"type": "object",
             "properties": {"path": {"type": "string"},
                            "content": {"type": "string"}},
             "required": ["path", "content"]},
            write_file,
        ))
        r.register(Tool(
            "edit_file", "Replace exact text in a file once.",
            {"type": "object",
             "properties": {"path": {"type": "string"},
                            "old_text": {"type": "string"},
                            "new_text": {"type": "string"}},
             "required": ["path", "old_text", "new_text"]},
            edit_file,
        ))
        r.register(Tool(
            "glob", "Find files matching a glob pattern; ** matches recursively.",
            {"type": "object",
             "properties": {"pattern": {"type": "string"}},
             "required": ["pattern"]},
            glob,
        ))
        r.register(Tool(
            "todo_add", "Add a plan step.",
            {"type": "object",
             "properties": {"text": {"type": "string"}},
             "required": ["text"]},
            self.todo.add,
        ))
        r.register(Tool(
            "todo_list", "List all plan steps.",
            {"type": "object", "properties": {}},
            lambda: self.todo.list(),
        ))
        r.register(Tool(
            "todo_update", "Update a step's status: pending / doing / done.",
            {"type": "object",
             "properties": {"id": {"type": "integer"},
                            "status": {"type": "string"}},
             "required": ["id", "status"]},
            self.todo.update,
        ))
        r.register(Tool(
            "load_skill", "Load a skill's full instructions by name.",
            {"type": "object",
             "properties": {"name": {"type": "string"}},
             "required": ["name"]},
            self.skills.load,
        ))

    def system_prompt(self, task: str) -> str:
        mem = retrieve(self.memory, task)
        lines = [
            f"You are a coding agent working in {WORKDIR}. "
            "Act, don't over-explain."
        ]
        lines.append("Plan first with todo_add; update status as you go.")
        if mem:
            lines.append("Relevant memory: "
                         + "; ".join(m["fact"] for m in mem))
        manifest = self.skills.manifest()
        if manifest:
            lines.append(
                "Available skills: "
                + ", ".join(f"{s['name']} ({s['description']})"
                            for s in manifest)
            )
        return "\n".join(lines)

    def dispatch(self, block) -> str:
        return self.registry.dispatch(block, self.permission)

    def readonly_tools(self) -> list[dict]:
        return [t for t in self.registry.schemas()
                if t["name"] in ("read_file", "glob")]

    def run_messages(self, messages: list, tools: list[dict] | None = None,
                     label: str = "main") -> str:
        tools = tools or self.registry.schemas()
        return run_loop(
            messages, self.model, self.system_prompt(""), tools,
            self.dispatch, tracer=self.tracer,
        )

    def run(self, task: str) -> str:
        messages = [{"role": "user", "content": task}]
        self.context.maybe_compact(messages)
        return self.run_messages(messages)
