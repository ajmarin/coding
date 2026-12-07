class Solution:
    def countSpecialIntegers(self, nums: list[int]) -> int:
        seq = [0] * 101
        prev = -1
        for n in nums:
            if n != prev:
                seq[n] += 1
            prev = n
        return sum(s == 1 for s in seq)
