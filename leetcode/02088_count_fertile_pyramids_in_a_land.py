class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        dp = [[0] * cols for _ in range(rows)]
        ans = 0

        def count_pyramids(rowrange) -> int:
            prev, res = None, 0
            for r in rowrange:
                row, dprow = grid[r], dp[r]
                for c in range(cols):
                    if not row[c]:
                        dprow[c] = -1
                    elif not prev or not c or c == cols - 1:
                        dprow[c] = 0
                    else:
                        tmp = 1 + min(prev[c - 1], prev[c], prev[c + 1])
                        res += tmp
                        dprow[c] = tmp
                prev = dprow
            return res

        return count_pyramids(range(rows)) + count_pyramids(range(rows - 1, -1, -1))
