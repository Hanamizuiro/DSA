from typing import Any


class Trie:
    def find_matches(self, document: str) -> set[str]:
        matches = set()

        for i in range(len(document)):
            current_level = self.root
            for j in range(i, len(document)):
                char = document[j]
                if char not in current_level:
                    break
                
                current_level = current_level[char]
                if self.end_symbol in current_level:
                    matches.add(document[i : j + 1])
                    
        return matches

    def __init__(self) -> None:
        self.root = {}
        self.end_symbol = "*"

    def add(self, word: str) -> None:
        current = self.root
        for letter in word:
            if letter not in current:
                current[letter] = {}
            current = current[letter]
        current[self.end_symbol] = True
