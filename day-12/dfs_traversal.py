"""Day 12: depth-first search (DFS) traversal of a graph.

Iterative DFS with an explicit stack. Neighbours are pushed in reverse
order so they are visited in the order they appear in the adjacency list,
matching the recursive version.
"""


def dfs_traversal(graph, start):
    """Return nodes reachable from start, in DFS pre-order.

    Nodes missing from graph are treated as having no neighbours.
    The input graph is not modified.
    """
    visited = set()
    order = []
    stack = [start]
    while stack:
        node = stack.pop()
        if node in visited:
            continue
        visited.add(node)
        order.append(node)
        for neighbour in reversed(graph.get(node, [])):
            if neighbour not in visited:
                stack.append(neighbour)
    return order


def _self_test():
    # Simple chain
    assert dfs_traversal({"A": ["B"], "B": ["C"], "C": []}, "A") == ["A", "B", "C"]
    # Branching: goes deep down the first branch before backtracking
    graph = {"A": ["B", "C"], "B": ["D"], "C": ["D"], "D": []}
    assert dfs_traversal(graph, "A") == ["A", "B", "D", "C"]
    # Cycle: each node visited once
    cyclic = {"A": ["B"], "B": ["A", "C"], "C": ["B"]}
    assert dfs_traversal(cyclic, "A") == ["A", "B", "C"]
    # Unreachable nodes are not included
    assert dfs_traversal({"A": [], "B": ["C"], "C": []}, "A") == ["A"]
    # Start node missing from graph
    assert dfs_traversal({}, "X") == ["X"]
    # Input graph is not modified
    original = {"A": ["B"], "B": []}
    dfs_traversal(original, "A")
    assert original == {"A": ["B"], "B": []}


if __name__ == "__main__":
    _self_test()
    print("All tests passed.")
    demo = {"A": ["B", "C"], "B": ["D", "E"], "C": ["F"], "D": [], "E": [], "F": []}
    print("DFS from A:", " -> ".join(dfs_traversal(demo, "A")))
