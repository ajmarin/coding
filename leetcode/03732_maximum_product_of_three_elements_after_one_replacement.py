class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        biggest, second = 0, 0
        for n in nums:
            x = abs(n)
            if x > biggest:
                second, biggest = biggest, x
            elif x > second:
                second = x
        return biggest * second * 10**5
