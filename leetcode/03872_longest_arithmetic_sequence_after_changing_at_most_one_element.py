class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)

        ans = 2
        suff = [1] * n
        gaps = [10**6] * n
        curr_len, prev, delta = 1, nums[-1], 10**6
        for i in range(n - 2, -1, -1):
            x = nums[i]
            if prev - x != delta:
                curr_len = 2
                delta = prev - x
            else:
                curr_len += 1
                ans = curr_len if curr_len > ans else ans
            suff[i] = curr_len
            gaps[i] = delta
            prev = x
        ans += 1
        if ans >= n:
            return n

        curr_len, prev, delta = 1, nums[0], 10**6
        for i in range(1, n - 1):
            gap = nums[i + 1] - prev
            if gap % 2 == 0:
                gap >>= 1
                if delta == gap:
                    ans = curr_len + 2 if curr_len + 2 > ans else ans
                if gaps[i + 1] == gap:
                    if delta == gap:
                        ans = max(ans, curr_len + 1 + suff[i + 1])
                    else:
                        ans = max(ans, suff[i + 1] + 2)
            ans = ans if ans > curr_len else curr_len + 1
            x = nums[i]
            if x - prev != delta:
                delta = x - prev
                curr_len = 2
            else:
                curr_len += 1
            prev = x
        return ans
