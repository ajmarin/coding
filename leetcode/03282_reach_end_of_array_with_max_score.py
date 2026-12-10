class Solution:
    def findMaximumScore(self, nums: List[int]) -> int:
        curr = score = pos = 0
        for i, n in enumerate(nums):
            if n > curr:
                score += (i - pos) * curr
                curr = n
                pos = i
        return score + (len(nums) - 1 - pos) * curr
