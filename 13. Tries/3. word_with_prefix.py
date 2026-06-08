from typing import Any


class Trie:
    def search_level(
        self, current_level: dict[str, Any], current_prefix: str, words: list[str]
    ) -> list[str]:
        if self.end_symbol in current_level:
            words.append(current_prefix)

        for character in sorted(current_level.keys()):
            if character != self.end_symbol:
                self.search_level(current_level[character], current_prefix + character, words)

        return words

    def words_with_prefix(self, prefix: str) -> list[str]:
        words = []
        current_level = self.root

        for char in prefix:
            if char not in current_level:
                return []
            current_level = current_level[char]

        return self.search_level(current_level, prefix, words)

    # don't touch below this line

    def __init__(self) -> None:
        self.root = {}
        self.end_symbol = "*"

    def add(self, word: str) -> None:
        current_level = self.root
        for letter in word:
            if letter not in current_level:
                current_level[letter] = {}
            current_level = current_level[letter]
        current_level[self.end_symbol] = True