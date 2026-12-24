"""Day 24: Longest Increasing Subsequence via patience sorting."""

from bisect import bisect_left


def lis_length(nums: list[int]) -> int:
    """Return the length of the longest strictly increasing subsequence."""
    tails: list[int] = []
    for num in nums:
        pos = bisect_left(tails, num)
        if pos == len(tails):
            tails.append(num)
        else:
            tails[pos] = num
    return len(tails)


def lis_sequence(nums: list[int]) -> list[int]:
    """Return one longest strictly increasing subsequence."""
    tails: list[int] = []
    tail_index: list[int] = []
    prev_index = [-1] * len(nums)
    for i, num in enumerate(nums):
        pos = bisect_left(tails, num)
        if pos == len(tails):
            tails.append(num)
            tail_index.append(i)
        else:
            tails[pos] = num
            tail_index[pos] = i
        if pos > 0:
            prev_index[i] = tail_index[pos - 1]
    if not tail_index:
        return []
    result = []
    i = tail_index[-1]
    while i != -1:
        result.append(nums[i])
        i = prev_index[i]
    return result[::-1]


if __name__ == "__main__":
    assert lis_length([10, 9, 2, 5, 3, 7, 101, 18]) == 4
    assert lis_length([0, 1, 0, 3, 2, 3]) == 4
    assert lis_length([7, 7, 7, 7]) == 1
    assert lis_length([]) == 0
    assert lis_length([5, 4, 3, 2, 1]) == 1
    seq = lis_sequence([10, 9, 2, 5, 3, 7, 101, 18])
    assert len(seq) == 4
    assert all(a < b for a, b in zip(seq, seq[1:]))
    assert lis_sequence([]) == []
    assert lis_sequence([7, 7, 7]) == [7]
    print("All tests passed")
