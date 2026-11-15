class Solution:
    def numOfSubarrays(self, arr: list[int]) -> int:
        even = odd = 0
        ans = 0
        for n in arr:
            if n & 1:
                even, odd = odd, even
                odd += 1
            else:
                even += 1
            ans += odd
        return ans % (10**9 + 7)
