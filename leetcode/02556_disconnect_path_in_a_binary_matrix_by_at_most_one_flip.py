class Solution:
    def isPossibleToCutPath(self, grid: list[list[int]]) -> bool:
        rows, cols = len(grid), len(grid[0])

        def dfs(r, c):
            if r == rows or c == cols or grid[r][c] == 0:
                return False
            if r == rows - 1 and c == cols - 1:
                return True
            grid[r][c] = 0
            return dfs(r + 1, c) or dfs(r, c + 1)

        dfs(0, 0)
        grid[0][0] = grid[-1][-1] = 1
        return not dfs(0, 0)
