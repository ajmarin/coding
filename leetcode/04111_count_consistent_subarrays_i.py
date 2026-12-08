class Solution:
    def countConsistent(self, nums: list[int]) -> int:
        n = len(nums)
        ans = 0

        for i in range(n):
            low = andval = nums[i]
            for x in nums[i:]:
                andval &= x
                low = low if low < x else x
                ans += andval == low
        return ans
