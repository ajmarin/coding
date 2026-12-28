class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)
        for i, v in enumerate(lights):
            if v:
                diff[max(0, i - v)] += 1
                diff[min(n, i + v + 1)] -= 1
        ans = curr = 0
        unlit = 2
        for i in range(n):
            curr += diff[i]
            if not curr:
                unlit += 1
            else:
                ans += unlit // 3
                unlit = 2
        return ans + unlit // 3
