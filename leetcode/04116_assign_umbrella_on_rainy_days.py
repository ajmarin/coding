class Solution:
    def assignUmbrella(self, rain: list[int]) -> list[str]:
        n = len(rain)
        a = b = 0
        ans = []

        for i, r in enumerate(rain):
            if not r:
                ans.append("None")
                continue
            if i + 1 < n and rain[i + 1] == 1:
                if a <= b:
                    ans.append("Alice")
                    a += 1
                else:
                    ans.append("Bob")
                    b += 1
            else:
                ans.append("Bob")
                b += 1
        return ans
