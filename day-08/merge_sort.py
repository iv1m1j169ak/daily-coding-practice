"""Day 8: merge sort（归并排序）.

把列表不断对半分，直到每份只剩一个元素（天然有序），
再把相邻的有序小份两两合并，每次取两边较小的元素，
最终得到一个完整有序的列表。分治思想，时间复杂度 O(n log n)。
"""


def merge_sort(numbers: list) -> list:
    """返回 numbers 升序排列后的新列表，不改动原列表。"""
    if len(numbers) <= 1:
        return list(numbers)
    mid = len(numbers) // 2
    left = merge_sort(numbers[:mid])
    right = merge_sort(numbers[mid:])
    return _merge(left, right)


def _merge(left: list, right: list) -> list:
    """把两个已升序的列表合并成一个升序列表。"""
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def main() -> None:
    numbers = [5, 2, 9, 1, 7, 3]
    print(f"{numbers} -> {merge_sort(numbers)}")


if __name__ == "__main__":
    # 自测
    assert merge_sort([]) == []
    assert merge_sort([7]) == [7]
    assert merge_sort([1, 2, 3]) == [1, 2, 3]
    assert merge_sort([3, 2, 1]) == [1, 2, 3]
    assert merge_sort([5, 2, 9, 1, 7, 3]) == [1, 2, 3, 5, 7, 9]
    assert merge_sort([4, 4, 2, 2, 1]) == [1, 2, 2, 4, 4]
    assert merge_sort([0, -3, 5, -1]) == [-3, -1, 0, 5]
    assert merge_sort([9, 8, 7, 6, 5, 4, 3, 2, 1, 0]) == list(range(10))
    original = [5, 2, 9, 1]
    assert merge_sort(original) == [1, 2, 5, 9]
    assert original == [5, 2, 9, 1]
    print("All tests passed.")
    main()
