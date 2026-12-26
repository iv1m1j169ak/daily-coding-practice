# Day 26 — Longest Palindromic Substring

Expand-around-center: try every center (single character and pair),
grow outward while both sides match, keep the longest span.
O(n^2) time, O(1) extra space — a lighter alternative to the DP table
used in the recent dynamic-programming exercises.
