class Solution:
    def minimumSum(self, nums: List[int]) -> int:
        n = len(nums)

        lowest = 10**9
        lowest_after = [10**9] * n
        for i in range(n - 1, -1, -1):
            lowest_after[i] = lowest
            lowest = lowest if lowest < nums[i] else nums[i]

        best = lowest = 10**9
        for i, x in enumerate(nums):
            if lowest < x > lowest_after[i]:
                score = lowest + lowest_after[i] + x
                best = best if best < score else score
            lowest = lowest if lowest < x else x
        return -(best == 10**9) | best
