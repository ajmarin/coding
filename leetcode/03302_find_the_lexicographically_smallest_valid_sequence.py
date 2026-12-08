class Solution:
    def validSequence(self, word1: str, word2: str) -> List[int]:
        l2 = len(word2)
        last = [-1] * l2 + [len(word1)]
        p2 = l2 - 1
        for p1 in range(len(word1) - 1, -1, -1):
            if word1[p1] == word2[p2]:
                last[p2] = p1
                if (p2 := p2 - 1) == -1:
                    break

        res = []
        changed = p2 = 0
        for p1, c in enumerate(word1):
            if p2 == l2:
                break
            if c == word2[p2]:
                res.append(p1)
                p2 += 1
            elif not changed and p1 < last[p2 + 1]:
                changed = True
                res.append(p1)
                p2 += 1
        return res if len(res) == l2 else []
