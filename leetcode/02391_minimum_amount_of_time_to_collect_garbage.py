class Solution:
    def garbageCollection(self, garbage: list[str], travel: list[int]) -> int:
        travel = [0, *accumulate(travel)]
        find_last = set("GMP")
        ans = 0
        for i in range(len(garbage) - 1, -1, -1):
            rem = set()
            ans += len(garbage[i])
            for c in find_last:
                if c in garbage[i]:
                    rem.add(c)
                    ans += travel[i]
            find_last -= rem
        return ans
