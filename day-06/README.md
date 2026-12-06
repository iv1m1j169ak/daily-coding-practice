# Day 6: 二分查找（Binary Search）

## 做法

`binary_search.py` 中的 `binary_search(sorted_list, target)` 在已排序的
升序列表中查找目标值：取中间元素比较，相等即返回下标；目标更大则
只在右半边继续找，更小则只在左半边继续找，直到区间为空返回 `-1`。

## 运行方法

```bash
python3 day-06/binary_search.py
```

脚本内置少量 `assert` 自测，全部通过后打印 `All tests passed.`，
并输出几个示例的查找结果。
