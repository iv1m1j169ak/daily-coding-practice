"""Day 15: Union-Find (disjoint set union).

Tracks which elements belong to the same group. find() uses path
compression and union() merges by size, so both operations are
almost constant time in practice.
"""


class UnionFind:
    """Disjoint sets over hashable elements, added on first use."""

    def __init__(self):
        self.parent = {}
        self.size = {}

    def _add(self, x):
        if x not in self.parent:
            self.parent[x] = x
            self.size[x] = 1

    def find(self, x):
        """Return the representative (root) of x's group."""
        self._add(x)
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        # Path compression: point everything on the way at the root.
        while self.parent[x] != root:
            self.parent[x], x = root, self.parent[x]
        return root

    def union(self, a, b):
        """Merge the groups of a and b. Return True if they were apart."""
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        self.size[ra] += self.size[rb]
        return True

    def connected(self, a, b):
        """Return True if a and b are in the same group."""
        return self.find(a) == self.find(b)


def _self_test():
    uf = UnionFind()
    # Initially everything is its own group
    assert not uf.connected("A", "B")
    assert uf.find("A") == "A"
    # Union connects, and reports whether a merge happened
    assert uf.union("A", "B") is True
    assert uf.connected("A", "B")
    assert uf.union("A", "B") is False
    # Connectivity is transitive through unions
    uf.union("B", "C")
    assert uf.connected("A", "C")
    # Separate groups stay separate
    uf.union("D", "E")
    assert not uf.connected("A", "D")
    assert uf.connected("D", "E")
    # Merging the two groups connects everything
    uf.union("C", "D")
    assert all(uf.connected(x, "A") for x in "BCDE")
    # Works with integers too
    nums = UnionFind()
    for i in range(5):
        nums.union(i, i + 1)
    assert nums.connected(0, 5)
    assert not nums.connected(0, 99)


if __name__ == "__main__":
    _self_test()
    print("All tests passed.")
    demo = UnionFind()
    for a, b in [("A", "B"), ("B", "C"), ("D", "E")]:
        demo.union(a, b)
    print("A connected to C:", demo.connected("A", "C"))
    print("A connected to D:", demo.connected("A", "D"))
