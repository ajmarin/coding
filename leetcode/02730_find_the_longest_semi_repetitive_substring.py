class Solution:
    def longestSemiRepetitiveSubstring(self, s: str) -> int:
        left = prev = -1
        ans = pairs = 0
        last_pair = -1
        for right, c in enumerate(s):
            if c == prev:
                pairs += 1
                if pairs > 1:
                    left = last_pair_start
                last_pair_start = right - 1
            ans = ans if ans > right - left else right - left
            prev = c
        return ans
