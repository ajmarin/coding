class Solution:
    def resultingString(self, s: str) -> str:
        last = "z"
        consecutive = set()
        for c in ascii_lowercase:
            consecutive.add((last, c))
            consecutive.add((c, last))
            last = c

        ans = []
        for c in s:
            if ans and (c, ans[-1]) in consecutive:
                ans.pop()
            else:
                ans.append(c)
        return "".join(ans)
