"""Day 23: Coin Change (fewest coins) via dynamic programming."""


def min_coins(coins: list[int], amount: int) -> int:
    """Return the fewest coins needed to make amount, or -1 if impossible."""
    unreachable = amount + 1
    dp = [0] + [unreachable] * amount
    for total in range(1, amount + 1):
        for coin in coins:
            if coin <= total:
                dp[total] = min(dp[total], dp[total - coin] + 1)
    return dp[amount] if dp[amount] != unreachable else -1


def coin_combination(coins: list[int], amount: int) -> list[int]:
    """Return one fewest-coin combination summing to amount, or [] if none."""
    unreachable = amount + 1
    dp = [0] + [unreachable] * amount
    choice = [-1] * (amount + 1)
    for total in range(1, amount + 1):
        for coin in coins:
            if coin <= total and dp[total - coin] + 1 < dp[total]:
                dp[total] = dp[total - coin] + 1
                choice[total] = coin
    if dp[amount] == unreachable:
        return []
    result = []
    total = amount
    while total > 0:
        coin = choice[total]
        result.append(coin)
        total -= coin
    return sorted(result, reverse=True)


if __name__ == "__main__":
    assert min_coins([1, 2, 5], 11) == 3
    assert min_coins([2], 3) == -1
    assert min_coins([1], 0) == 0
    assert min_coins([1, 3, 4], 6) == 2
    assert min_coins([186, 419, 83, 408], 6249) == 20
    combo = coin_combination([1, 2, 5], 11)
    assert sum(combo) == 11 and len(combo) == 3
    assert coin_combination([2], 3) == []
    assert coin_combination([1, 3, 4], 6) == [3, 3]
    print("All tests passed")
