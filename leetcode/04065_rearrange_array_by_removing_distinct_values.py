class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        counts = [0] * 101
        pairs = []
        for n in nums:
            pairs.append((counts[n], n))
            counts[n] += 1
        pairs.sort()
        return [p[1] for p in pairs]
