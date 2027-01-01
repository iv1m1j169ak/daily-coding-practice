"""Day 32: Sliding Window Maximum with a monotonic deque."""

from collections import deque


def max_sliding_window(nums: list[int], k: int) -> list[int]:
    """Return the maximum of every length-k window, left to right."""
    if k <= 0 or k > len(nums):
        return []
    window: deque[int] = deque()
    result = []
    for i, value in enumerate(nums):
        while window and window[0] <= i - k:
            window.popleft()
        while window and nums[window[-1]] <= value:
            window.pop()
        window.append(i)
        if i >= k - 1:
            result.append(nums[window[0]])
    return result


if __name__ == "__main__":
    assert max_sliding_window([1, 3, -1, -3, 5, 3, 6, 7], 3) == [3, 3, 5, 5, 6, 7]
    assert max_sliding_window([1], 1) == [1]
    assert max_sliding_window([9, 11], 2) == [11]
    assert max_sliding_window([4, 3, 2, 1], 2) == [4, 3, 2]
    assert max_sliding_window([1, 2], 3) == []
    assert max_sliding_window([], 1) == []
    print("All tests passed")
