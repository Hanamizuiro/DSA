from typing import Any


class Trie:
    def exists(self, word: str) -> bool:
        current_dictionary = self.root
        for letters in word:
            if letters not in current_dictionary:
                return False
            current_dictionary = current_dictionary[letters]

        return self.end_symbol in current_dictionary

    # don't touch below this line

    def add(self, word: str) -> None:
        current = self.root
        for letter in word:
            if letter not in current:
                current[letter] = {}
            current = current[letter]
        current[self.end_symbol] = True

    def __init__(self) -> None:
        self.root = {}
        self.end_symbol = "*"
