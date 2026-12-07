class Solution:
    def countRotations(self, s: str, k: int) -> int:
        pairs = sum(a == b for a, b in pairwise(s + s[0]))
        return len(s) - pairs if k == pairs else pairs if k == pairs - 1 else 0
