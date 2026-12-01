class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab, ac, bc, abc = map(lambda x: lcm(*x), ((a, b), (a, c), (b, c), (a, b, c)))
        f = lambda x: x // a + x // b + x // c + x // abc - x // ab - x // ac - x // bc
        return bisect_left(range(min(n * min(a, b, c), 2_000_000_001)), n, key=f)
