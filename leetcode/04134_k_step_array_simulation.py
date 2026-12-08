class Solution:
    def simulateArray(self, nums: list[int], k: int) -> list[int]:
        n = len(nums)
        for _ in range(k):
            updated = nums[:]
            for i in range(n):
                z = nums[i]
                if i and z > prev:
                    updated[i] += 1
                if i + 1 < n and z <= nums[i + 1]:
                    updated[i] -= 1
                prev = z
            nums = updated
        return nums
