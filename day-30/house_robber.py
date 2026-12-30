"""Day 30: House Robber via dynamic programming."""


def rob(nums: list[int]) -> int:
    """Return the most that can be taken without taking adjacent houses."""
    prev2, prev1 = 0, 0
    for value in nums:
        prev2, prev1 = prev1, max(prev1, prev2 + value)
    return prev1


def robbed_indices(nums: list[int]) -> list[int]:
    """Return indices of one optimal selection."""
    n = len(nums)
    dp = [0] * (n + 1)
    for i, value in enumerate(nums, start=1):
        dp[i] = max(dp[i - 1], (dp[i - 2] if i >= 2 else 0) + value)
    indices = []
    i = n
    while i > 0:
        if dp[i] == dp[i - 1]:
            i -= 1
        else:
            indices.append(i - 1)
            i -= 2
    return indices[::-1]


if __name__ == "__main__":
    assert rob([1, 2, 3, 1]) == 4
    assert rob([2, 7, 9, 3, 1]) == 12
    assert rob([]) == 0
    assert rob([5]) == 5
    assert rob([2, 1, 1, 2]) == 4
    chosen = robbed_indices([2, 7, 9, 3, 1])
    assert sum([2, 7, 9, 3, 1][i] for i in chosen) == 12
    assert all(b - a > 1 for a, b in zip(chosen, chosen[1:]))
    print("All tests passed")
