class Solution:
    def beautifulIndices(self, s: str, a: str, b: str, k: int) -> List[int]:
        ai, bi = s.find(a), s.find(b)
        ans = []
        while ai != -1 and bi != -1:
            if abs(ai - bi) <= k:
                ans.append(ai)
                ai = s.find(a, ai + 1)
            elif ai > bi:
                bi = s.find(b, ai - k)
            else:
                ai = s.find(a, bi - k)
        return ans
