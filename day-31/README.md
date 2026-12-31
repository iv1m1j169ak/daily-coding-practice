# Day 31 — Unique Paths

Grid dynamic programming: paths into a cell are the sum of paths from
above and from the left, kept in a single rolling row.

- `unique_paths(m, n)` — O(m × n) time, O(n) space.
- `unique_paths_with_obstacles(grid)` — blocked cells contribute zero.

Run: `python3 day-31/unique_paths.py`
