class Solution:
    def createGrid(self, m: int, n: int, k: int) -> list[str]:
        templates = {
            1: [["."]],
            2: [["..", ".."]],
            3: [["..", "..", ".."], ["...", "..."]],
            4: [["..", "..", "..", ".."], ["....", "...."], ["..#", "...", "#.."]],
        }
        for t in templates[k]:
            tr, tc = len(t), len(t[0])
            if tr > m or tc > n:
                continue
            ans = [["#"] * n for _ in range(m)]
            for r in range(tr):
                for c in range(tc):
                    ans[r][c] = t[r][c]
            for r in range(tr, m):
                ans[r][-1] = "."
            for c in range(tc, n):
                ans[tr - 1][c] = "."
            return ["".join(row) for row in ans]
        return []
