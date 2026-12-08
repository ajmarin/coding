class Solution:
    def maxRemoval(self, nums: List[int], queries: List[List[int]]) -> int:
        Q = len(queries)
        queries.sort()

        diff = [0] * (len(nums) + 1)
        active_queries = q = 0
        max_heap = []

        for i, n in enumerate(nums):
            active_queries += diff[i]
            while q < Q and queries[q][0] == i:
                heappush_max(max_heap, queries[q][1])
                q += 1
            while active_queries < n and max_heap and max_heap[0] >= i:
                active_queries += 1
                diff[heappop_max(max_heap) + 1] -= 1
            if active_queries < n:
                return -1

        return len(max_heap)
