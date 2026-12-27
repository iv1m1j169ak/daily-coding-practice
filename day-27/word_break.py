"""Day 27 — Word break (dynamic programming over prefixes)."""


def word_break(s: str, words: list[str]) -> bool:
    """Return True if s can be segmented into words from the list."""
    word_set = set(words)
    # dp[i] is True when s[:i] can be segmented.
    dp = [False] * (len(s) + 1)
    dp[0] = True
    for end in range(1, len(s) + 1):
        for start in range(end):
            if dp[start] and s[start:end] in word_set:
                dp[end] = True
                break
    return dp[len(s)]


def word_segmentation(s: str, words: list[str]) -> list[str]:
    """Return one segmentation of s, or [] when none exists."""
    word_set = set(words)
    # prev[i] is the start index of the last word in a segmentation of s[:i].
    prev: list[int | None] = [None] * (len(s) + 1)
    prev[0] = -1
    for end in range(1, len(s) + 1):
        for start in range(end):
            if prev[start] is not None and s[start:end] in word_set:
                prev[end] = start
                break
    if prev[len(s)] is None:
        return []
    parts: list[str] = []
    end = len(s)
    while end > 0:
        start = prev[end]
        assert start is not None
        parts.append(s[start:end])
        end = start
    return parts[::-1]


if __name__ == "__main__":
    assert word_break("leetcode", ["leet", "code"]) is True
    assert word_break("applepenapple", ["apple", "pen"]) is True
    assert word_break("catsandog", ["cats", "dog", "sand", "and", "cat"]) is False
    assert word_break("", ["a"]) is True
    assert word_segmentation("leetcode", ["leet", "code"]) == ["leet", "code"]
    assert word_segmentation("catsandog", ["cats", "dog", "sand", "and", "cat"]) == []
    print("All tests passed")
