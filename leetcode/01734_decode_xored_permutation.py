class Solution:
    def decode(self, encoded: list[int]) -> list[int]:
        curr = 0
        for i in range(1, len(encoded) + 2):
            curr ^= i
        for e in encoded[1::2]:
            curr ^= e
        ans = [curr]
        for e in encoded:
            curr ^= e
            ans.append(curr)
        return ans
