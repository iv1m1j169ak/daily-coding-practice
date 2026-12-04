"""Day 4: palindrome check（回文判断）.

判断一个字符串在忽略大小写、空格和标点后，是否为回文。
例如 "A man, a plan, a canal: Panama" 是回文。
"""


def is_palindrome(text: str) -> bool:
    """忽略大小写、空格和标点，判断 text 是否为回文。"""
    cleaned = "".join(ch.lower() for ch in text if ch.isalnum())
    return cleaned == cleaned[::-1]


def main() -> None:
    examples = [
        "racecar",
        "A man, a plan, a canal: Panama",
        "hello",
        "12321",
        "",
    ]
    for example in examples:
        print(f"{example!r}: {is_palindrome(example)}")


if __name__ == "__main__":
    # 自测
    assert is_palindrome("racecar") is True
    assert is_palindrome("RaceCar") is True
    assert is_palindrome("A man, a plan, a canal: Panama") is True
    assert is_palindrome("hello") is False
    assert is_palindrome("12321") is True
    assert is_palindrome("12345") is False
    assert is_palindrome("") is True
    assert is_palindrome("a") is True
    assert is_palindrome("No 'x' in Nixon") is True
    print("All tests passed.")
    main()
