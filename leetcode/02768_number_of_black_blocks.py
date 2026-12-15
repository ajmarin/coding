class Solution:
    def countBlackBlocks(
        self, m: int, n: int, coordinates: List[List[int]]
    ) -> List[int]:
        cnt = {}
        maxx, maxy = m - 1, n - 1

        for x, y in coordinates:
            for dx, dy in ((0, 0), (-1, 0), (0, -1), (-1, -1)):
                nx, ny = x + dx, y + dy
                if 0 <= nx < maxx and 0 <= ny < maxy:
                    cnt[nx, ny] = cnt.get((nx, ny), 0) + 1
        ans = [(m - 1) * (n - 1) - len(cnt)] + [0] * 4
        for v in cnt.values():
            ans[v] += 1
        return ans
