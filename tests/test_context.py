from harness.context.manager import ContextManager


def _result_message(content: str) -> dict:
    return {
        "role": "user",
        "content": [{
            "type": "tool_result",
            "tool_use_id": "x",
            "content": content,
        }],
    }


def test_archives_large_old_results_and_restores():
    manager = ContextManager()
    messages = [_result_message("x" * 2000) for _ in range(5)]

    manager._archive_old_pairs(messages, keep_recent=2)

    contents = [
        b["content"] for m in messages for b in m["content"]
    ]
    archived = [c for c in contents if str(c).startswith("[archived")]
    assert archived, "old large results should be archived"

    aid = list(manager._archive)[0]
    restored = manager.restore(aid)
    assert restored.startswith("x" * 100)
    assert manager.restore("nonexistent") == "Error: archived block not found"


def test_small_results_are_kept():
    manager = ContextManager()
    messages = [_result_message("short") for _ in range(5)]
    manager._archive_old_pairs(messages, keep_recent=2)
    contents = [b["content"] for m in messages for b in m["content"]]
    assert not any(str(c).startswith("[archived") for c in contents)
