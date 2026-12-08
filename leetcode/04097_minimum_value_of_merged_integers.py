class Solution:
    def minMergedInteger(self, nums: list[int]) -> int:
        def merge(a: int, b: int) -> int:
            return int(str(a) + str(b))

        return min(merge(nums[i], nums[i + 1]) for i in range(0, len(nums), 2))
