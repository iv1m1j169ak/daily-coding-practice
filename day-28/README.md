# Day 28 — Longest Common Subsequence

Rolling-array dynamic programming: `dp[j]` holds the LCS length for the
processed prefix of `a` against `b[:j]`, updated in O(len(a) * len(b)) time
and O(len(b)) space.

Run: `python longest_common_subsequence.py`
