"""Day 5: prime check（素数判断）.

判断一个整数是否为素数（质数）：大于 1，且除了 1 和自身外没有其他约数。
"""


def is_prime(n: int) -> bool:
    """判断 n 是否为素数。"""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    divisor = 3
    while divisor * divisor <= n:
        if n % divisor == 0:
            return False
        divisor += 2
    return True


def main() -> None:
    examples = [0, 1, 2, 3, 4, 17, 25, 97, 100]
    for example in examples:
        print(f"{example}: {is_prime(example)}")


if __name__ == "__main__":
    # 自测
    assert is_prime(0) is False
    assert is_prime(1) is False
    assert is_prime(2) is True
    assert is_prime(3) is True
    assert is_prime(4) is False
    assert is_prime(17) is True
    assert is_prime(25) is False
    assert is_prime(97) is True
    assert is_prime(100) is False
    assert is_prime(-7) is False
    print("All tests passed.")
    main()
