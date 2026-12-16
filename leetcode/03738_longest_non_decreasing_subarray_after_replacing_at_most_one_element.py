class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        curr, prev = 0, 10**9
        right = [0] * (n + 1)
        for i in range(n - 1, -1, -1):
            x = nums[i]
            right[i] = curr = curr + 1 if x <= prev else 1
            prev = x
        curr, prev = 0, -(10**9)
        longest = min(n, max(right) + 1)
        for i, x in enumerate(nums):
            # combine
            if i < n - 1 and prev <= nums[i + 1]:
                cand = curr + 1 + right[i + 1]
                longest = cand if cand > longest else longest
            # update curr
            longest = longest if longest > curr else curr + 1
            curr = curr + 1 if x >= prev else 1
            prev = x
        return longest
