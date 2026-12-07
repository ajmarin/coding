class Solution:
    def minQueenMoves(self, source: list[int], target: list[int]) -> int:
        if source == target:
            return 0
        sx, sy = source
        tx, ty = target
        return 2 - (sx == tx or sy == ty or sx + sy == tx + ty or sy - sx == ty - tx)
