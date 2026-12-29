class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        req = [0] * n
        for a, b in edges:
            req[b] |= 1 << a

        states = [(1 << i, req[i], score[i]) for i in range(n)]
        dp = [-1] * (1 << n)
        dp[0] = 0

        for mask in range(1 << n):
            if dp[mask] == -1:
                continue
            curr = dp[mask]
            mult = mask.bit_count() + 1
            for bit, req, val in states:
                if mask & bit or req & mask != req:
                    continue
                nxt = mask | bit
                cand = curr + mult * val
                if cand > dp[nxt]:
                    dp[nxt] = cand
        return dp[-1]
