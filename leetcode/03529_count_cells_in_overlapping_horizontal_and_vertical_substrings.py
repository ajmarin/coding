class Solution:
    def countCells(self, grid: List[List[str]], pattern: str) -> int:
        rows, cols = len(grid), len(grid[0])
        plen = len(pattern)

        hstr = "".join("".join(r) for r in grid)
        vstr = "".join("".join(c) for c in zip(*grid))
        matches = [0] * len(hstr)

        def collect_indices(s: str) -> set[int]:
            i, high = -1, 0
            res = []
            while (i := s.find(pattern, i + 1)) != -1:
                res.extend(range(max(i, high), i + plen))
                high = i + plen
            return res

        for i in collect_indices(hstr):
            matches[i] += 1
        for i in collect_indices(vstr):
            matches[(i % rows) * cols + i // rows] += 1
        return sum(m == 2 for m in matches)
