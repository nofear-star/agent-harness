# Agent Harness

一个最小的、非参数化的 coding agent harness 底座：模型权重不动，所有进化发生在 harness 外部工件（技能、记忆、上下文策略、规则库）上。

## 快速开始

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # 填入 ANTHROPIC_API_KEY / MODEL_ID
python -m harness --task "列出当前目录的文件"
```

不带 `--task` 进入交互 REPL，输入 `q` 退出。

## 目录结构

```
src/harness/
  core/        模型接入层、主循环、配置
  tools/       工具定义、注册表、bash/文件/搜索
  permission/  权限规则与审批管线
  todo.py      计划清单
  subagent.py  子代理（独立消息列表）
  skills/      技能目录与按需加载
  context/     块模型、上下文管理器、可插拔策略（课题核心）
  memory/      记忆存储、检索、整理
  tracing/     轨迹日志与指标埋点
tests/         注册表、权限、上下文单测
examples/      示例任务与示例技能
policy/        上下文策略工件（课题阶段回写）
```

## 对应教程章节

| 模块 | 教程章节 |
|---|---|
| 主循环 | s01 Agent Loop |
| 工具注册表 | s02 Tool Use |
| 权限管线 | s03 Permission |
| TodoWrite | s05 TodoWrite |
| 子代理 | s06 Subagent |
| 技能加载 | s07 Skill Loading |
| 上下文管理 | s08 Context Compact |
| 记忆 | s09 Memory |
| 集成运行时 | s15 Integrated Harness |

## 已知限制

- 模型接入层目前走 Anthropic SDK；换 OpenAI 兼容接口只改 `core/adapter.py`。
- 上下文策略 v1 是固定启发式；课题阶段替换为反馈回写的非参数策略工件。
- 钩子、任务图、后台任务、MCP、多代理协作、工作流、目标闭环属于第二阶段。
