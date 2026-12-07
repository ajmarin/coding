class Solution:
    def countSpecialIntegers(self, nums: list[int]) -> int:
        pos = [[] for _ in range(101)]
        for i, n in enumerate(nums):
            pos[n].append(i)

        return sum(len(p) == 3 and p[2] - p[1] == p[1] - p[0] for p in pos)
