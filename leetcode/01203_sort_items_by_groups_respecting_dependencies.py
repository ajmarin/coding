class Solution:
    def sortItems(
        self, n: int, m: int, group: list[int], beforeItems: list[list[int]]
    ) -> list[int]:
        deg = [0] * n
        after = [[] for _ in range(n)]
        groups = [[] for _ in range(m)]
        group_deg = [0] * m
        groupless = []

        for i, g in enumerate(group):
            if g != -1:
                groups[g].append(i)
            else:
                groupless.append(i)
        for i, nums in enumerate(beforeItems):
            gi = group[i]
            for u in nums:
                after[u].append(i)
                if group[u] == gi:
                    deg[i] += 1
                else:
                    if gi != -1:
                        group_deg[gi] += 1
                    else:
                        deg[i] += 1

        ans = []
        groupless_free = deque([u for u in groupless if deg[u] == 0])
        group_q = deque([g for g, d in enumerate(group_deg) if d == 0])
        while groupless_free or group_q:
            while groupless_free:
                u = groupless_free.popleft()
                ans.append(u)
                for v in after[u]:
                    gv = group[v]
                    if gv != -1:
                        group_deg[gv] -= 1
                        if group_deg[gv] == 0:
                            group_q.append(gv)
                    else:
                        deg[v] -= 1
                        if deg[v] == 0:
                            groupless_free.append(v)
            if not group_q:
                continue
            g = group_q.popleft()
            members = groups[g]
            q = deque([u for u in members if deg[u] == 0])
            while q:
                u = q.popleft()
                ans.append(u)
                for v in after[u]:
                    gv = group[v]
                    if gv == g:
                        deg[v] -= 1
                        if deg[v] == 0:
                            q.append(v)
                    elif gv != -1:
                        group_deg[gv] -= 1
                        if group_deg[gv] == 0:
                            group_q.append(gv)
                    else:
                        deg[v] -= 1
                        if deg[v] == 0:
                            groupless_free.append(v)
        return ans if len(ans) == n else []
