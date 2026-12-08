class Solution:
    def countDominantElements(self, nums: list[int]) -> int:
        if (n := len(nums)) == 1:
            return 1
        ans = (nums[0] >= nums[1]) + (nums[-1] >= nums[-2])
        prev = nums[0]
        for i in range(1, n - 1):
            ans += 2 * nums[i] >= prev + nums[i + 1]
            prev = nums[i]
        return ans
