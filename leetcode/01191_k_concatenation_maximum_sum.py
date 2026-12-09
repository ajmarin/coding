MOD = 10**9 + 7


def kadane(arr: list[int]) -> int:
    best = curr = 0
    for n in arr:
        curr += n
        if curr < 0:
            curr = 0
        best = best if best > curr else curr
    return best


class Solution:
    def kConcatenationMaxSum(self, arr: list[int], k: int) -> int:
        single = kadane(arr)
        if k < 2:
            return single % MOD

        total = sum(arr)
        if all(x >= 0 for x in arr):
            return (total * k) % MOD

        max_pref = max_suff = pref = suff = 0
        for i in range(len(arr)):
            pref += arr[i]
            max_pref = max_pref if max_pref >= pref else pref
            suff += arr[~i]
            max_suff = max_suff if max_suff >= suff else suff

        if total < 0:
            return max(single, max_pref + max_suff) % MOD

        return (
            max(single + (k - 1) * total, max_pref + max_suff + (k - 2) * total) % MOD
        )
