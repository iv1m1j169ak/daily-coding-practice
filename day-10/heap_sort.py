"""Day 10: heap sort（堆排序）.

把列表建成一个最大堆：父节点总是不小于子节点。
反复把堆顶（最大值）移到末尾，再对剩余部分重新调整成堆，
直到全部排好。原地排序，时间复杂度 O(n log n)。
"""


def _sift_down(numbers: list, heap_size: int, root: int) -> None:
    """把下标 root 的元素向下沉，直到以 root 为根的子树满足最大堆性质。"""
    while True:
        largest = root
        left = 2 * root + 1
        right = 2 * root + 2
        if left < heap_size and numbers[left] > numbers[largest]:
            largest = left
        if right < heap_size and numbers[right] > numbers[largest]:
            largest = right
        if largest == root:
            return
        numbers[root], numbers[largest] = numbers[largest], numbers[root]
        root = largest


def heap_sort(numbers: list) -> list:
    """返回 numbers 升序排列后的新列表，不改动原列表。"""
    result = list(numbers)
    n = len(result)
    # 自下而上建最大堆：从最后一个非叶节点开始调整。
    for i in range(n // 2 - 1, -1, -1):
        _sift_down(result, n, i)
    # 逐个把堆顶最大值换到末尾，再对剩余部分重新成堆。
    for end in range(n - 1, 0, -1):
        result[0], result[end] = result[end], result[0]
        _sift_down(result, end, 0)
    return result


def main() -> None:
    numbers = [5, 2, 9, 1, 7, 3]
    print(f"{numbers} -> {heap_sort(numbers)}")


if __name__ == "__main__":
    # 自测
    assert heap_sort([]) == []
    assert heap_sort([7]) == [7]
    assert heap_sort([1, 2, 3]) == [1, 2, 3]
    assert heap_sort([3, 2, 1]) == [1, 2, 3]
    assert heap_sort([5, 2, 9, 1, 7, 3]) == [1, 2, 3, 5, 7, 9]
    assert heap_sort([4, 4, 2, 2, 1]) == [1, 2, 2, 4, 4]
    assert heap_sort([0, -3, 5, -1]) == [-3, -1, 0, 5]
    assert heap_sort([9, 8, 7, 6, 5, 4, 3, 2, 1, 0]) == list(range(10))
    assert heap_sort([3, 3, 3]) == [3, 3, 3]
    original = [5, 2, 9, 1]
    assert heap_sort(original) == [1, 2, 5, 9]
    assert original == [5, 2, 9, 1]
    print("All tests passed.")
    main()
