class Solution:
    def earliestSecondToMarkIndices(
        self, nums: List[int], changeIndices: List[int]
    ) -> int:
        C, N = len(changeIndices), len(nums)
        if len(set(changeIndices)) < N or sum(nums) + N > C:
            return -1

        def possible(t: int) -> bool:
            last = [-1] * N
            for i in range(t):
                last[changeIndices[i]] = i
            op1 = marked = 0
            for s in range(t):
                ci = changeIndices[s]
                if s != last[ci]:
                    op1 += 1
                    continue
                if op1 < nums[ci]:
                    return False
                op1 -= nums[ci]
                marked += 1
                if marked == N:
                    return True
            return False

        changeIndices = [c - 1 for c in changeIndices]
        first = [-1] * N
        for i in range(C - 1, -1, -1):
            first[changeIndices[i]] = i

        low, high = max(first) + 1, C + 1
        while low < high:
            mid = (low + high) // 2
            if not possible(mid):
                low = mid + 1
            else:
                high = mid
        return low if low <= C and possible(low) else -1
