PRIMES = [2]
for n in range(3, 1001, 2):
    if all(n % p for p in PRIMES):
        PRIMES.append(n)


class Solution:
    def minOperations(self, nums: List[int]) -> int:
        @cache
        def op(x: int) -> int:
            for p in PRIMES:
                if p * p > x:
                    return False, -1
                if x % p == 0:
                    return True, p
            return False, -1

        ans = 0
        for pos in range(len(nums) - 1, 0, -1):
            while nums[pos] < nums[pos - 1]:
                success, res = op(nums[pos - 1])
                if not success:
                    return -1
                nums[pos - 1] = res
                ans += 1
        return ans
