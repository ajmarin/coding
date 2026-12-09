class Solution:
    def numberOfComponents(self, properties: List[List[int]], k: int) -> int:
        n = len(properties)
        parent = list(range(n))

        def find(x: int) -> int:
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x: int, y: int) -> bool:
            x, y = find(x), find(y)
            if x == y:
                return False
            parent[y] = x
            return True

        def get_mask(arr: List[int]) -> int:
            mask = 0
            for x in arr:
                mask |= 1 << x
            return mask

        properties = [get_mask(p) for p in properties]
        ans = n
        for i, pi in enumerate(properties):
            pi = properties[i]
            for j in range(i + 1, n):
                if (pi & properties[j]).bit_count() >= k:
                    ans -= union(i, j)
        return ans
