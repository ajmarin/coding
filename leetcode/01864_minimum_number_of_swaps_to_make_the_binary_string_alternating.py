class Solution:
    def minSwaps(self, s: str) -> int:
        if abs(s.count("1") - s.count("0")) > 1:
            return -1

        n = len(s)
        h = (n + 1) // 2

        def transform(start: str):
            goal = (start * h)[:n]
            mismatches = sum(a != b for a, b in zip(s, goal))
            return 10**9 if mismatches & 1 else mismatches // 2

        ans = min(transform("10"), transform("01"))
        return -(ans == 10**9) | ans
