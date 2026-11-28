class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        factors, prices = zip(*items)
        count = [0] * (len(items) + 1)
        for f in factors:
            count[f] += 1

        @cache
        def gain(f: int) -> int:
            return sum(count[f::f]) - 1

        cheapest = min(prices)
        h = [(p, f) for f, p in items if p < 2 * cheapest]
        heapify(h)
        ans = 0
        while h and h[0][0] <= budget:
            price, factor = heappop(h)
            pairs = min(gain(factor), budget // price)
            ans += 2 * pairs
            budget -= pairs * price
        return ans + budget // cheapest
