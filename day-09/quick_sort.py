"""Day 9: quick sort（快速排序）.

选一个基准元素，把列表分成小于、等于、大于基准的三部分，
再对小于和大于的两部分递归排序，最后拼起来。
分治思想，平均时间复杂度 O(n log n)，最坏 O(n^2)。
"""


def quick_sort(numbers: list) -> list:
    """返回 numbers 升序排列后的新列表，不改动原列表。"""
    if len(numbers) <= 1:
        return list(numbers)
    pivot = numbers[len(numbers) // 2]
    less = [x for x in numbers if x < pivot]
    equal = [x for x in numbers if x == pivot]
    greater = [x for x in numbers if x > pivot]
    return quick_sort(less) + equal + quick_sort(greater)


def main() -> None:
    numbers = [5, 2, 9, 1, 7, 3]
    print(f"{numbers} -> {quick_sort(numbers)}")


if __name__ == "__main__":
    # 自测
    assert quick_sort([]) == []
    assert quick_sort([7]) == [7]
    assert quick_sort([1, 2, 3]) == [1, 2, 3]
    assert quick_sort([3, 2, 1]) == [1, 2, 3]
    assert quick_sort([5, 2, 9, 1, 7, 3]) == [1, 2, 3, 5, 7, 9]
    assert quick_sort([4, 4, 2, 2, 1]) == [1, 2, 2, 4, 4]
    assert quick_sort([0, -3, 5, -1]) == [-3, -1, 0, 5]
    assert quick_sort([9, 8, 7, 6, 5, 4, 3, 2, 1, 0]) == list(range(10))
    assert quick_sort([3, 3, 3]) == [3, 3, 3]
    original = [5, 2, 9, 1]
    assert quick_sort(original) == [1, 2, 5, 9]
    assert original == [5, 2, 9, 1]
    print("All tests passed.")
    main()
