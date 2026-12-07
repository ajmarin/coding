class Solution:
    def minRotations(self, s: str) -> int:
        ans = prev = 0
        for c in s:
            dist = abs(int(c) - prev)
            ans += min(10 - dist, dist)
            prev = int(c)
        return ans
