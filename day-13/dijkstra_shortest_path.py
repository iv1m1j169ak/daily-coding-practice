"""Day 13: Dijkstra's shortest path in a weighted graph.

Uses a min-heap as the priority queue. Each time the closest unsettled
node is popped, its distance is final, so its neighbours can be relaxed.
"""

import heapq


def dijkstra(graph, start):
    """Return the shortest distance from start to every reachable node.

    graph maps a node to a list of (neighbour, weight) pairs; weights
    must be non-negative. Nodes missing from graph have no outgoing
    edges, and unreachable nodes are left out of the result.
    """
    distances = {start: 0}
    heap = [(0, start)]
    while heap:
        dist, node = heapq.heappop(heap)
        if dist > distances.get(node, float("inf")):
            continue  # stale heap entry, a shorter path already won
        for neighbour, weight in graph.get(node, []):
            new_dist = dist + weight
            if new_dist < distances.get(neighbour, float("inf")):
                distances[neighbour] = new_dist
                heapq.heappush(heap, (new_dist, neighbour))
    return distances


def _self_test():
    # Direct edge is not always the cheapest route
    graph = {"A": [("B", 1), ("C", 4)], "B": [("C", 2)], "C": []}
    assert dijkstra(graph, "A") == {"A": 0, "B": 1, "C": 3}
    # Longer chain beats an expensive shortcut
    graph = {
        "A": [("B", 2), ("D", 10)],
        "B": [("C", 2)],
        "C": [("D", 2)],
        "D": [],
    }
    assert dijkstra(graph, "A") == {"A": 0, "B": 2, "C": 4, "D": 6}
    # Unreachable nodes are omitted
    graph = {"A": [("B", 1)], "B": [], "C": [("A", 1)]}
    assert dijkstra(graph, "A") == {"A": 0, "B": 1}
    # Start node missing from graph
    assert dijkstra({}, "X") == {"X": 0}
    # Zero-weight edges are fine
    graph = {"A": [("B", 0)], "B": [("C", 5)], "C": []}
    assert dijkstra(graph, "A") == {"A": 0, "B": 0, "C": 5}
    # Input graph is not modified
    original = {"A": [("B", 1)], "B": []}
    dijkstra(original, "A")
    assert original == {"A": [("B", 1)], "B": []}


if __name__ == "__main__":
    _self_test()
    print("All tests passed.")
    demo = {
        "A": [("B", 1), ("C", 4)],
        "B": [("C", 2), ("D", 5)],
        "C": [("D", 1)],
        "D": [],
    }
    print("Shortest distances from A:", dijkstra(demo, "A"))
