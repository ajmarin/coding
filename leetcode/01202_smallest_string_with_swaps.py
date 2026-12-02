class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        viz = [False] * n
        adj = [[] for _ in range(n)]

        for a, b in pairs:
            adj[a].append(b)
            adj[b].append(a)

        def dfs(u: int):
            viz[u] = True
            reached = [u]
            for v in adj[u]:
                if not viz[v]:
                    reached += dfs(v)
            return reached

        ans = list(s)

        for u in range(n):
            if viz[u] or not adj[u]:
                continue
            reached = dfs(u)
            to_sort = []
            for i in reached:
                to_sort.append(s[i])
            for idx, c in zip(sorted(reached), sorted(to_sort)):
                ans[idx] = c
        return "".join(ans)
