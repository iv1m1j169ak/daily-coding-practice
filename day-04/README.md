# Day 4: 回文判断（Palindrome Check）

## 做法

`palindrome_check.py` 中的 `is_palindrome(text)` 先把字符串规范化：
只保留字母和数字，并统一转小写，然后比较规范化后的字符串与其反转
是否相等。忽略大小写、空格和标点符号。

## 运行方法

```bash
python3 day-04/palindrome_check.py
```

脚本内置少量 `assert` 自测，全部通过后打印 `All tests passed.`，
并输出几个示例的判断结果。
