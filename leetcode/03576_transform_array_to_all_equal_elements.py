class Solution:
    def canMakeEqual(self, nums: List[int], k: int) -> bool:
        n = len(nums)
        t = sum(nums)

        def enforce(t: int) -> int:
            ops, mult = 0, 1
            for i in range(n - 1):
                if nums[i] * mult != t:
                    mult = -1
                    ops += 1
                    if ops > k:
                        break
                    continue
                mult = 1
            return ops <= k and nums[-1] * mult == t

        return ((n - t) % 4 == 0 and enforce(1)) or ((t + n) % 4 == 0 and enforce(-1))
