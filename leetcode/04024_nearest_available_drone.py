class Solution:
    def nearestDrone(self, drones: list[list[int]], target: list[int]) -> int:
        tx, ty = target
        best = 10**6
        ans = -1
        for i, (x, y, r) in enumerate(drones):
            md = abs(x - tx) + abs(y - ty)
            if md <= r and md < best:
                best = md
                ans = i
        return ans
