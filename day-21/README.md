# Day 21: Edit Distance

Dynamic programming continued after Day 20's knapsack: `dp[i][j]` is the
minimum edits (insert / delete / substitute) to turn `word1[:i]` into
`word2[:j]`, built from the three neighbouring cells.

Run: `python3 day-21/edit_distance.py`
