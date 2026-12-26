"""Day 26 — Longest palindromic substring (expand around center)."""


def longest_palindrome(s: str) -> str:
    """Return the longest palindromic substring of s (first one on ties)."""
    if not s:
        return ""

    def expand(left: int, right: int) -> tuple[int, int]:
        while left >= 0 and right < len(s) and s[left] == s[right]:
            left -= 1
            right += 1
        return left + 1, right  # [start, end) of the palindrome

    start, end = 0, 1
    for i in range(len(s)):
        for lo, hi in (expand(i, i), expand(i, i + 1)):
            if hi - lo > end - start:
                start, end = lo, hi
    return s[start:end]


if __name__ == "__main__":
    assert longest_palindrome("babad") == "bab"
    assert longest_palindrome("cbbd") == "bb"
    assert longest_palindrome("a") == "a"
    assert longest_palindrome("") == ""
    assert longest_palindrome("racecar") == "racecar"
    assert longest_palindrome("abca") == "a"
    print("All tests passed")
