class Solution:
    def maximizeTheProfit(self, n: int, offers: List[List[int]]) -> int:
        offers.sort()

        dp = [0] * (n + 1)
        ans, left = 0, -1
        for s, e, gold in offers:
            while left < s:
                left += 1
                dp[left] = max(dp[left], dp[left - 1])
            cand = dp[s - 1] + gold
            dp[e] = cand if cand > dp[e] else dp[e]
            ans = ans if ans >= cand else cand

        return ans
