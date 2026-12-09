# Day 9: 快速排序（Quick Sort）

## 做法

`quick_sort.py` 中的 `quick_sort(numbers)` 返回升序排列的新列表，
不改动原列表：取中间元素作基准，把列表分成小于、等于、大于基准的三部分，
再对小于和大于的两部分递归排序，最后拼起来。分治思想，
平均时间复杂度 O(n log n)，最坏 O(n^2)。

## 运行方法

```bash
python3 day-09/quick_sort.py
```

脚本内置少量 `assert` 自测，全部通过后打印 `All tests passed.`，
并输出一个示例的排序结果。
