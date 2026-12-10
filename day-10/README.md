# Day 10: 堆排序（Heap Sort）

## 做法

`heap_sort.py` 中的 `heap_sort(numbers)` 返回升序排列的新列表，
不改动原列表：先把列表建成最大堆（父节点不小于子节点），
再反复把堆顶最大值移到末尾，对剩余部分重新调整成堆，
直到全部排好。原地排序，时间复杂度 O(n log n)。

## 运行方法

```bash
python3 day-10/heap_sort.py
```

脚本内置少量 `assert` 自测，全部通过后打印 `All tests passed.`，
并输出一个示例的排序结果。
