def summarize(records: list[dict]) -> dict:
    tools = [r for r in records if r.get("event") == "tool"]
    return {
        "tool_calls": len(tools),
        "tools": sorted({r["tool"] for r in tools}),
    }
