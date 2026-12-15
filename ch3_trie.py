class TrieNode:
    def __init__(self):
        self.children: dict[str, TrieNode] = {}
        self.isEndOfWord = False

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        curr = self.root

        for letter in word:
            if letter not in curr.children:
                curr.children[letter] = TrieNode()
            curr = curr.children[letter]
        curr.isEndOfWord = True

    def search(self, word: str) -> bool:
        curr = self.root

        for letter in word:
            if letter not in curr.children:
                return False
            curr = curr.children[letter]

        return curr.isEndOfWord

    def startsWith(self, word: str) -> bool:
        curr = self.root

        for letter in word:
            if letter not in curr.children:
                return False

            curr = curr.children[letter]

        return True
