"""Day 33: Trie with insert, search, and prefix lookup."""


class Trie:
    def __init__(self):
        self.children = {}
        self.is_end = False

    def insert(self, word: str) -> None:
        node = self
        for ch in word:
            node = node.children.setdefault(ch, Trie())
        node.is_end = True

    def _walk(self, prefix: str):
        node = self
        for ch in prefix:
            if ch not in node.children:
                return None
            node = node.children[ch]
        return node

    def search(self, word: str) -> bool:
        node = self._walk(word)
        return node is not None and node.is_end

    def starts_with(self, prefix: str) -> bool:
        return self._walk(prefix) is not None


if __name__ == "__main__":
    trie = Trie()
    for word in ["apple", "app", "banana"]:
        trie.insert(word)
    assert trie.search("apple")
    assert trie.search("app")
    assert not trie.search("appl")
    assert trie.starts_with("appl")
    assert not trie.starts_with("bananas")
    print("All tests passed")
