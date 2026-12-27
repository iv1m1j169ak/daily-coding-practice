# Day 27 — Word Break

Dynamic programming over string prefixes, continuing the DP thread
from Day 23's coin change and Day 26's longest palindromic substring:
`dp[i]` is true when the prefix `s[:i]` can be segmented, and each
position looks back for a dictionary word ending there.

- `word_break(s, words)` — O(n^2) time, O(n) space.
- `word_segmentation(s, words)` — reconstructs one segmentation
  from predecessor links, or returns `[]` when none exists.

Run: `python3 word_break.py`
