class UnionFind:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.size = [1] * n
        self.n = n
        self.sets = n

    def find(self, x: int) -> int:
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x: int, y: int) -> bool:
        x, y = self.find(x), self.find(y)
        if x == y:
            return False
        if self.size[x] < self.size[y]:
            x, y = y, x
        self.parent[y] = x
        self.size[x] += self.size[y]
        self.sets -= 1
        return True

    def connected(self, x: int, y: int) -> bool:
        return self.find(x) == self.find(y)


class Solution:
    def friendRequests(
        self, n: int, restrictions: list[list[int]], requests: list[list[int]]
    ) -> list[bool]:
        uf = UnionFind(n)
        ans = []
        for xi, yi in requests:
            x, y = uf.find(xi), uf.find(yi)
            if x == y:
                ans.append(True)
                continue
            valid = True
            for ui, vi in restrictions:
                u, v = uf.find(ui), uf.find(vi)
                if (x == u and y == v) or (x == v and y == u):
                    valid = False
                    break
            if valid:
                uf.union(x, y)
            ans.append(valid)
        return ans
