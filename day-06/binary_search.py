"""Day 6: binary search（二分查找）.

在一个已排序的升序列表中查找目标值，返回它的下标；
找不到时返回 -1。每次比较都排除一半的候选区间。
"""


def binary_search(sorted_list: list, target: int) -> int:
    """在已排序列表中查找 target，返回下标，未找到返回 -1。"""
    left = 0
    right = len(sorted_list) - 1
    while left <= right:
        mid = (left + right) // 2
        if sorted_list[mid] == target:
            return mid
        if sorted_list[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


def main() -> None:
    numbers = [2, 5, 9, 14, 21, 34, 55]
    for target in [2, 21, 55, 10]:
        print(f"{target}: {binary_search(numbers, target)}")


if __name__ == "__main__":
    # 自测
    assert binary_search([], 1) == -1
    assert binary_search([7], 7) == 0
    assert binary_search([7], 3) == -1
    assert binary_search([2, 5, 9, 14, 21], 2) == 0
    assert binary_search([2, 5, 9, 14, 21], 21) == 4
    assert binary_search([2, 5, 9, 14, 21], 9) == 2
    assert binary_search([2, 5, 9, 14, 21], 10) == -1
    assert binary_search([2, 5, 9, 14, 21], 100) == -1
    assert binary_search([2, 5, 9, 14, 21], 0) == -1
    print("All tests passed.")
    main()
