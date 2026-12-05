# Day 5: 素数判断（Prime Check）

## 做法

`prime_check.py` 中的 `is_prime(n)` 先排除小于 2 的数和偶数，
再从 3 开始用奇数试除到 `sqrt(n)`：能整除即合数，否则为素数。

## 运行方法

```bash
python3 day-05/prime_check.py
```

脚本内置少量 `assert` 自测，全部通过后打印 `All tests passed.`，
并输出几个示例的判断结果。
