class Solution:
    def cyclicShift(
        self, n: int, grid: list[list[int]], rowShift: list[int], colShift: list[int]
    ) -> list[list[int]]:
        res = [[0] * n for _ in range(n)]
        for r in range(n):
            for c in range(n):
                col = (c - rowShift[r]) % n
                res[(r - colShift[col]) % n][col] = grid[r][c]
        return res
