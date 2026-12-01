def retrieve(store, query: str, limit: int = 5) -> list[dict]:
    """初版关键词匹配；embedding 检索第二阶段接入。"""
    q = query.lower()
    hits = [e for e in store.all() if q in e["fact"].lower()]
    return hits[:limit]
