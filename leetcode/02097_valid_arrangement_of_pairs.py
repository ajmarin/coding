class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        deg = defaultdict(int)
        conn = defaultdict(list)
        for a, b in pairs:
            deg[b] += 1
            deg[a] -= 1
            conn[b].append(a)

        ans = []

        def dfs(u):
            while conn[u]:
                dfs(conn[u].pop())
            ans.append(u)

        dfs(next((n for n, d in deg.items() if d == 1), pairs[0][0]))
        return [*map(list, pairwise(ans))]
