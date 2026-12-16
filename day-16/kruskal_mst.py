"""Day 16: Kruskal's minimum spanning tree.

Builds the cheapest set of edges that connects every vertex, by
sorting edges by weight and adding each one that joins two separate
components. Component tracking reuses the Union-Find idea from Day 15.
"""


class UnionFind:
    """Disjoint sets with path compression and union by size."""

    def __init__(self, elements):
        self.parent = {x: x for x in elements}
        self.size = {x: 1 for x in elements}

    def find(self, x):
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[x] != root:
            self.parent[x], x = root, self.parent[x]
        return root

    def union(self, a, b):
        """Merge a's and b's groups. Return False if already together."""
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        self.size[ra] += self.size[rb]
        return True


def kruskal(vertices, edges):
    """Return (mst_edges, total_weight) for an undirected weighted graph.

    edges is an iterable of (u, v, weight). If the graph is
    disconnected, the result is a minimum spanning forest.
    """
    uf = UnionFind(vertices)
    mst = []
    total = 0
    for u, v, w in sorted(edges, key=lambda e: e[2]):
        if uf.union(u, v):
            mst.append((u, v, w))
            total += w
            if len(mst) == len(vertices) - 1:
                break
    return mst, total


def _self_test():
    # Triangle: the two cheap edges win, the expensive one would cycle
    mst, total = kruskal("ABC", [("A", "B", 1), ("B", "C", 2), ("A", "C", 5)])
    assert total == 3
    assert len(mst) == 2

    # Square with a diagonal: MST uses three sides, never the diagonal
    edges = [
        ("A", "B", 1), ("B", "C", 2), ("C", "D", 3),
        ("D", "A", 4), ("A", "C", 10),
    ]
    mst, total = kruskal("ABCD", edges)
    assert total == 6
    assert ("A", "C", 10) not in mst

    # A single vertex needs no edges
    assert kruskal(["X"], []) == ([], 0)

    # Disconnected graph: spanning forest, one tree per component
    mst, total = kruskal("ABCD", [("A", "B", 1), ("C", "D", 2)])
    assert total == 3
    assert len(mst) == 2

    # Equal weights: any MST is fine, total must still be minimal
    mst, total = kruskal("ABC", [("A", "B", 1), ("B", "C", 1), ("A", "C", 1)])
    assert total == 2
    assert len(mst) == 2


if __name__ == "__main__":
    _self_test()
    print("All tests passed.")
    vertices = ["A", "B", "C", "D"]
    edges = [
        ("A", "B", 1), ("B", "C", 2), ("C", "D", 3),
        ("D", "A", 4), ("A", "C", 10),
    ]
    mst, total = kruskal(vertices, edges)
    print("MST edges:", mst)
    print("Total weight:", total)
