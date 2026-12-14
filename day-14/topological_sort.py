"""Day 14: Topological sort of a directed acyclic graph (DAG).

Uses Kahn's algorithm: repeatedly emit a node with indegree zero and
remove its outgoing edges. If some nodes never reach indegree zero,
the graph has a cycle and no topological order exists.
"""

from collections import deque


def topological_sort(graph):
    """Return a topological order of graph, or None if it has a cycle.

    graph maps a node to its outgoing neighbours. Neighbours missing
    from graph are still included, with no outgoing edges.
    """
    indegree = {node: 0 for node in graph}
    for neighbours in graph.values():
        for neighbour in neighbours:
            indegree[neighbour] = indegree.get(neighbour, 0) + 1

    queue = deque(node for node, deg in indegree.items() if deg == 0)
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbour in graph.get(node, []):
            indegree[neighbour] -= 1
            if indegree[neighbour] == 0:
                queue.append(neighbour)

    return order if len(order) == len(indegree) else None


def _self_test():
    # Simple chain keeps its order
    assert topological_sort({"A": ["B"], "B": ["C"], "C": []}) == ["A", "B", "C"]
    # Diamond: A first, D last, B and C in between (either order)
    order = topological_sort({"A": ["B", "C"], "B": ["D"], "C": ["D"], "D": []})
    assert order[0] == "A" and order[-1] == "D" and set(order[1:3]) == {"B", "C"}
    # A cycle has no topological order
    assert topological_sort({"A": ["B"], "B": ["A"]}) is None
    # Self-loop is a cycle too
    assert topological_sort({"A": ["A"]}) is None
    # Neighbour missing from the graph is still included
    assert topological_sort({"A": ["B"]}) == ["A", "B"]
    # Empty graph, empty order
    assert topological_sort({}) == []
    # Every edge points forward in the result
    graph = {"cook": ["eat"], "shop": ["cook"], "eat": ["wash"]}
    order = topological_sort(graph)
    pos = {node: i for i, node in enumerate(order)}
    assert all(pos[u] < pos[v] for u, vs in graph.items() for v in vs)


if __name__ == "__main__":
    _self_test()
    print("All tests passed.")
    demo = {"shop": ["cook"], "cook": ["eat"], "eat": ["wash"], "wash": []}
    print("Example order:", " -> ".join(topological_sort(demo)))
