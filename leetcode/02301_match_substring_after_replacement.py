class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        rep = defaultdict(set)
        for a, b in mappings:
            rep[a].add(b)

        return any(
            all(a == b or a in rep[b] for a, b in zip(s[start:], sub))
            for start in range(len(s) - len(sub) + 1)
        )
