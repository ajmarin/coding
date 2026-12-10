class Solution:
    def averageWaitingTime(self, customers: list[list[int]]) -> float:
        t = wait = 0
        for arrive, cook_time in customers:
            t = (t if t > arrive else arrive) + cook_time
            wait += t - arrive
        return wait / len(customers)
