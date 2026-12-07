class Solution:
    def countIntersectingIntervals(self, intervals: list[list[int]]) -> int:
        intervals.sort()

        available = []
        ans = 0
        for start, end in intervals:
            while available and available[0] < start:
                heappop(available)
            ans += len(available)
            heappush(available, end)

        return ans
