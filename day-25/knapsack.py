"""Day 25 — 0/1 Knapsack

Classic dynamic programming: given item weights and values and a capacity,
pick each item at most once to maximise total value. Continues the DP thread
from Day 22 (LCS), Day 23 (coin change) and Day 24 (LIS).
"""


def knapsack_value(weights, values, capacity):
    """Maximum total value fitting in `capacity`. O(n * capacity) time."""
    dp = [0] * (capacity + 1)
    for w, v in zip(weights, values):
        for c in range(capacity, w - 1, -1):
            dp[c] = max(dp[c], dp[c - w] + v)
    return dp[capacity]


def knapsack_items(weights, values, capacity):
    """Indices of one optimal selection, reconstructed from the DP table."""
    n = len(weights)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        w, v = weights[i - 1], values[i - 1]
        for c in range(capacity + 1):
            dp[i][c] = dp[i - 1][c]
            if c >= w:
                dp[i][c] = max(dp[i][c], dp[i - 1][c - w] + v)
    chosen, c = [], capacity
    for i in range(n, 0, -1):
        if dp[i][c] != dp[i - 1][c]:
            chosen.append(i - 1)
            c -= weights[i - 1]
    return sorted(chosen)


if __name__ == "__main__":
    w, v = [1, 3, 4, 5], [1, 4, 5, 7]
    assert knapsack_value(w, v, 7) == 9
    assert knapsack_items(w, v, 7) == [1, 2]
    assert knapsack_value([], [], 10) == 0
    assert knapsack_items([], [], 10) == []
    assert knapsack_value([5], [10], 4) == 0
    assert knapsack_value([2, 2], [3, 3], 2) == 3  # each item at most once
    assert knapsack_value([1, 2, 3], [6, 10, 12], 5) == 22
    print("All tests passed")
