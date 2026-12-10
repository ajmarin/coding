class Solution:
    def minIncrementForUnique(self, nums: list[int]) -> int:
        nums.sort()
        ans, prev = 0, -1
        for n in nums:
            if n <= prev:
                prev += 1
                ans += prev - n
            else:
                prev = n
        return ans
