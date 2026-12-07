"""Day 7: bubble sort（冒泡排序）.

从头到尾反复比较相邻元素，把较大的往后换，
每趟把当前最大的元素“冒泡”到末尾，直到全部有序。
"""


def bubble_sort(numbers: list) -> list:
    """返回 numbers 升序排列后的新列表，不改动原列表。"""
    result = list(numbers)
    n = len(result)
    for end in range(n - 1, 0, -1):
        swapped = False
        for i in range(end):
            if result[i] > result[i + 1]:
                result[i], result[i + 1] = result[i + 1], result[i]
                swapped = True
        if not swapped:
            break
    return result


def main() -> None:
    numbers = [5, 2, 9, 1, 7, 3]
    print(f"{numbers} -> {bubble_sort(numbers)}")


if __name__ == "__main__":
    # 自测
    assert bubble_sort([]) == []
    assert bubble_sort([7]) == [7]
    assert bubble_sort([1, 2, 3]) == [1, 2, 3]
    assert bubble_sort([3, 2, 1]) == [1, 2, 3]
    assert bubble_sort([5, 2, 9, 1, 7, 3]) == [1, 2, 3, 5, 7, 9]
    assert bubble_sort([4, 4, 2, 2, 1]) == [1, 2, 2, 4, 4]
    assert bubble_sort([0, -3, 5, -1]) == [-3, -1, 0, 5]
    original = [5, 2, 9, 1]
    assert bubble_sort(original) == [1, 2, 5, 9]
    assert original == [5, 2, 9, 1]
    print("All tests passed.")
    main()
