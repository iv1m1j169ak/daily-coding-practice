# Day 8: 归并排序（Merge Sort）

## 做法

`merge_sort.py` 中的 `merge_sort(numbers)` 返回升序排列的新列表，
不改动原列表：先把列表不断对半分，直到每份只剩一个元素，
再用 `_merge` 把相邻的有序小份两两合并，每次取两边较小的元素，
最终得到完整有序的列表。分治思想，时间复杂度 O(n log n)。

## 运行方法

```bash
python3 day-08/merge_sort.py
```

脚本内置少量 `assert` 自测，全部通过后打印 `All tests passed.`，
并输出一个示例的排序结果。
