import argparse

from harness.agent import AgentHarness


def main() -> None:
    ap = argparse.ArgumentParser(description="Minimal coding agent harness")
    ap.add_argument("--task", help="run a single task and exit")
    args = ap.parse_args()

    harness = AgentHarness()

    if args.task:
        print(harness.run(args.task))
        return

    print("harness REPL. Type q to quit.\n")
    while True:
        try:
            query = input("harness >> ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if not query:
            continue
        if query in ("q", "exit"):
            break
        print(harness.run(query))
        print()


if __name__ == "__main__":
    main()
