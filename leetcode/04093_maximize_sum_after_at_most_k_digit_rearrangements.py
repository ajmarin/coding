class Solution:
    def maximizeSum(self, nums: list[int], k: int) -> int:
        gains = [int("".join(sorted(str(n), reverse=True))) - n for n in nums]
        gains.sort()
        return sum(nums) + sum(gains[-k:])
