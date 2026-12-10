class Solution:
    def restoreArray(self, adjacentPairs: list[list[int]]) -> list[int]:
        g = defaultdict(list)
        for a, b in adjacentPairs:
            g[a].append(b)
            g[b].append(a)
        first = next(x for x, adj in g.items() if len(adj) == 1)
        ans = [first, g[first][0]]
        prev = ans[-1]
        while True:
            cand = g[prev]
            for x in cand:
                if x != ans[-2]:
                    ans.append(prev := x)
                    break
            else:
                break
        return ans
