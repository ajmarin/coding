class Solution:
    def minImpossibleOR(self, nums: List[int]) -> int:
        nums_set = set(n for n in nums if n & (n - 1) == 0)
        ans = 1
        while ans in nums_set:
            ans <<= 1
        return ans
