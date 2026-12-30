# Day 30 — House Robber

Dynamic programming over a row of houses: at each house, either skip it
or take it plus the best total from two houses back.

- `rob(nums)` — O(n) time, O(1) space.
- `robbed_indices(nums)` — reconstructs one optimal selection, O(n) space.

Run: `python3 day-30/house_robber.py`
