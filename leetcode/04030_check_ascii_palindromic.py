BIN = {c: f"{ord(c):08b}" for c in ascii_lowercase}


class Solution:
    def isPalindromic(self, s: str) -> bool:
        return all(BIN[s[i]] == BIN[s[~i]][::-1] for i in range(1 + len(s) // 2))
