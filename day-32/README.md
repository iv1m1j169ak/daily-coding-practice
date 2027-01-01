# Day 32 — Sliding Window Maximum

A monotonic decreasing deque holds candidate indices for the current
window, so each element enters and leaves once.

- `max_sliding_window(nums, k)` — O(n) time, O(k) space.

Run: `python3 day-32/sliding_window_maximum.py`
