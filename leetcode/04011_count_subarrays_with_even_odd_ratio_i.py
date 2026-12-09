class Solution:
    def countRatioSubarrays(self, nums: list[int], a: int, b: int) -> int:
        n = len(nums)
        ans = 0
        for start in range(n):
            even = odd = 0
            for i in range(start, n):
                if nums[i] & 1:
                    odd += a
                else:
                    even += b
                ans += even <= odd
        return ans
