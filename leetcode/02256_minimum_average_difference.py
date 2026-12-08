class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        left, right = 0, sum(nums)
        avg_diff = 10**10
        ans = -1
        rdiv = len(nums)
        for i, x in enumerate(nums, start=1):
            right -= x
            rdiv -= 1
            left += x
            diff = abs(left // i - right // (rdiv or 1))
            if diff < avg_diff:
                avg_diff = diff
                ans = i - 1
        return ans
