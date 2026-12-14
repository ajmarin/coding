class Solution:
    def maxNumOfMarkedIndices(self, nums: List[int]) -> int:
        n = len(nums)
        nums.sort()
        i = 0
        for j in range(n - n // 2, n):
            i += 2 * nums[i] <= nums[j]
        return 2 * i
