from dataclasses import dataclass


@dataclass
class TodoItem:
    id: int
    text: str
    status: str = "pending"


class TodoStore:
    def __init__(self):
        self._items: list[TodoItem] = []
        self._next = 1

    def add(self, text: str) -> str:
        item = TodoItem(self._next, text)
        self._items.append(item)
        self._next += 1
        return f"Added #{item.id}: {text}"

    def list(self) -> str:
        if not self._items:
            return "(no todos)"
        return "\n".join(
            f"#{i.id} [{i.status}] {i.text}" for i in self._items
        )

    def update(self, id: int, status: str) -> str:
        for item in self._items:
            if item.id == id:
                item.status = status
                return f"#{id} -> {status}"
        return f"Error: #{id} not found"
