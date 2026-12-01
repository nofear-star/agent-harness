def consolidate(store) -> str:
    """任务结束后整理：去重。课题阶段再加合并、降权、淘汰权重。"""
    seen: set[str] = set()
    deduped: list[dict] = []
    for entry in store.all():
        if entry["fact"] not in seen:
            seen.add(entry["fact"])
            deduped.append(entry)
    return f"Consolidated: {len(store.all())} -> {len(deduped)} entries"
