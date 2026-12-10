class Solution:
    def numberOfWeakCharacters(self, properties: list[list[int]]) -> int:
        properties.sort(key=lambda p: (-p[0], p[1]))

        ans = maxd = 0
        for _, d in properties:
            if d < maxd:
                ans += 1
            else:
                maxd = d
        return ans
