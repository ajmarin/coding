FIB = [0, 1]
while FIB[-1] <= 10**9:
    FIB.append(FIB[-1] + FIB[-2])
FIB = set(FIB)


class Solution:
    def threeFibonacciSum(self, n: int) -> bool:
        return n % 2 == 0 and n >> 1 in FIB
