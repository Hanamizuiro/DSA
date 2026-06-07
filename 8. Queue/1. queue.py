from typing import Any


class Queue:
    def __init__(self) -> None:
        self.items: list[Any] = []

    def push(self, item: Any) -> None:
        self.items.insert(0, item)

    def pop(self) -> Any:
        if not self.items:
            return None
        return self.items.pop()

    def peek(self) -> Any:
        if not self.items:
            return None
        return self.items[-1]

    def size(self) -> int:
        return len(self.items)
  