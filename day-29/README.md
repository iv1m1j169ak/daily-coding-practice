# Day 29 — Coin Change

Dynamic programming for the fewest coins needed to make an amount,
following the earlier dynamic-programming exercises.

- `min_coins(coins, amount)` — O(amount × len(coins)) time, O(amount) space; returns -1 when the amount cannot be formed.
- `coin_combination(coins, amount)` — reconstructs one fewest-coin combination from the DP table.

Run: `python3 day-29/coin_change.py`
