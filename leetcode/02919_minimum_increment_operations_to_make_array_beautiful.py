class Solution:
    def minIncrementOperations(self, nums: List[int], k: int) -> int:
        a = b = c = 0
        for x in nums:
            a, b, c = b, c, min(a, b, c) + max(k - x, 0)
        return min(a, b, c)
