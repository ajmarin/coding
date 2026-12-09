class Solution:
    def lexSmallest(self, s: str) -> str:
        best = s
        for k in range(1, len(s) + 1):
            best = min(best, s[:k][::-1] + s[k:], s[:-k] + s[-k:][::-1])
        return best
