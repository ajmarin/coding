def compute_prefix_bigger_than(
    matrix: list[list[int]], threshold: int
) -> list[list[int]]:
    rows, cols = len(matrix), len(matrix[0])
    res = [[0] * cols for _ in range(rows)]
    for r, row in enumerate(matrix):
        cnt = 0
        prev = res[r - 1] if r else [0] * cols
        res_row = res[r]
        for c, val in enumerate(row):
            cnt += val > threshold
            res_row[c] = cnt + prev[c]
    return res


class Solution:
    def countLocalMaximums(self, matrix: list[list[int]]) -> int:
        ans = 0
        prefix = [compute_prefix_bigger_than(matrix, v) for v in range(201)]
        rows, cols = len(matrix), len(matrix[0])

        def get_prefix_val(pfx: list[list[int]], r: int, c: int) -> int:
            if r < 0 or c < 0:
                return 0
            return pfx[min(r, rows - 1)][min(c, cols - 1)]

        for r, row in enumerate(matrix):
            for c, val in enumerate(row):
                if val == 0:
                    continue
                pfx = prefix[val]
                total = get_prefix_val(pfx, r + val, c + val)
                total -= get_prefix_val(pfx, r - val - 1, c + val)
                total -= get_prefix_val(pfx, r + val, c - val - 1)
                total += get_prefix_val(pfx, r - val - 1, c - val - 1)
                for dr, dc in ((-val, -val), (-val, val), (val, -val), (val, val)):
                    nr = r + dr
                    if nr < 0 or nr >= rows:
                        continue
                    nc = c + dc
                    if nc < 0 or nc >= cols:
                        continue
                    if matrix[nr][nc] > val:
                        total -= 1
                ans += total == 0
        return ans
