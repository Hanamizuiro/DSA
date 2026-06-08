from typing import Any


class HashMap:
    def key_to_index(self, key: str) -> int:
        char_sum = sum(ord(char) for char in key)
        return char_sum % len(self.hashmap)

    # don't touch below this line

    def __init__(self, size: int) -> None:
        self.hashmap = [None for i in range(size)]

    def __repr__(self) -> str:
        buckets = []
        for v in self.hashmap:
            if v != None:
                buckets.append(v)
        return str(buckets)