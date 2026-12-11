class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        i, j, slen = 0, 0, len(s)
        for c in t:
            if c == s[j] and (j := j + 1) == slen:
                return True
            if c == s[i]:
                if (i := i + 1) == slen:
                    return True
            elif j <= i:
                if (j := i + 1) == slen:
                    return True
        return False
