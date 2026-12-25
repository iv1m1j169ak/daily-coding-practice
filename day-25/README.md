# Day 25 — 0/1 Knapsack

Dynamic programming over items and capacity, continuing the DP thread from
Day 22's longest common subsequence, Day 23's coin change and Day 24's
longest increasing subsequence.

- `knapsack_value(weights, values, capacity)` — O(n · capacity) time,
  O(capacity) space via a rolling row scanned backwards.
- `knapsack_items(weights, values, capacity)` — reconstructs one optimal
  selection from the full DP table.

Run: `python3 knapsack.py`
