class Solution:
    def maxProductPair(self, nums: list[int], target: int) -> list[int]:
        n = len(nums)
        best = -50_000
        ans = [-1, -1]
        for i in range(n):
            ni = nums[i]
            for j in range(i + 1, n):
                nj = nums[j]
                if ni == nj or ni + nj != target or ni * nj <= best:
                    continue
                best = ni * nj
                ans = [i, j] if nums[i] > nums[j] else [j, i]
        return ans
