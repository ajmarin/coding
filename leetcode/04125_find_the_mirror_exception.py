class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        nums_set = set(nums)
        for n in nums:
            if int(str(n)[::-1]) not in nums_set:
                return n
        return -1
