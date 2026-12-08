class Solution:
    def peakValleyDifference(self, nums: list[int]) -> int:
        n = len(nums)
        ans = 0
        for i in range(1, n - 1):
            if nums[i - 1] < nums[i] > nums[i + 1]:
                ans += nums[i]
            elif nums[i - 1] > nums[i] < nums[i + 1]:
                ans -= nums[i]
        return ans
